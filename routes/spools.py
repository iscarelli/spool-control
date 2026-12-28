"""Rotas de rolos (spools): cadastro/edição, pesagem, etiquetas (PDF/PNG/QR),
registro Niimbot e pesagem rápida."""
import io
import math
import re
from datetime import date
from flask import (
    render_template, request, redirect, url_for, session, flash, Response, abort, jsonify,
)
import database as db
import labels as lbl
import niimbot_registry as reg
import notify
import logger as log_cfg
from app import (app, _safe_next, login_required, write_required, admin_required, t, _parse_price,
                 public_base_url, _label_spool, _currency_meta, hexcolor, localdate)

log = log_cfg.get_logger()


def _filaments_with_color_display():
    """Enriquece a lista de filamentos com color_display para o dropdown de novo spool."""
    result = []
    for f in db.list_filaments():
        d = dict(f)
        d["color_display"] = d.get("color_name", "").strip() or (db.classify_color(d.get("color_hex")) or "")
        result.append(d)
    return result


def _spools_with_color_display(spools):
    """Anexa color_display a cada rolo p/ a coluna Cor da lista (nome informado ou,
    na falta, o balde derivado do hexa)."""
    out = []
    for s in spools:
        d = dict(s)
        d["color_display"] = (d.get("color_name") or "").strip() or (db.classify_color(d.get("color_hex")) or "")
        out.append(d)
    return out


def _group_spools(spools):
    """Agrupa rolos NUNCA pesados do mesmo filamento (e mesmo estado ativo) em um grupo;
    rolo já pesado fica sozinho. Mantém a ordem da lista (primeira aparição do grupo)."""
    groups, index = [], {}
    for s in spools:
        if s["last_weighed_at"] is None:
            key = (s["filament_id"], s["active"])
            if key in index:
                index[key]["spools"].append(s)
                continue
            index[key] = {"spools": [s]}
            groups.append(index[key])
        else:
            groups.append({"spools": [s]})
    return groups


@app.route("/spools")
@login_required
def spools_list():
    active_only = request.args.get("all") != "1"
    q = request.args.get("q", "").strip()
    color = request.args.get("color", "").strip()
    if q:
        spools = db.search_spools(q)
        active_only = True
    elif color:
        # Filtro vindo do /stats: agrupa pelo balde de cor derivado do hexa.
        spools = [s for s in db.list_spools(active_only=True)
                  if db.classify_color(s["color_hex"]) == color]
        active_only = True
    else:
        spools = db.list_spools(active_only=active_only)
    # IDs recém-cadastrados em lote (?created=1,2,3) — a lista oferece a fila p/ todos.
    created_ids = [int(x) for x in request.args.get("created", "").split(",") if x.isdigit()]
    # "Agrupar": ?group=1/0 grava na sessão; sem parâmetro vale o valor da sessão (padrão desligado).
    g_arg = request.args.get("group")
    if g_arg in ("0", "1"):
        session["spools_grouped"] = g_arg == "1"
    grouped = bool(session.get("spools_grouped", False))
    spools = _spools_with_color_display(spools)
    groups = _group_spools(spools) if grouped else []
    keep = {k: v for k, v in (("all", request.args.get("all")), ("q", q), ("color", color),
                              ("created", request.args.get("created"))) if v}
    group_toggle_url = url_for("spools_list", group="0" if grouped else "1", **keep)
    return render_template("spools/list.html", spools=spools,
                           grouped=grouped, groups=groups, group_toggle_url=group_toggle_url,
                           active_only=active_only, q=q, color=color,
                           queue_ids=db.queue_ids(), created_ids=created_ids)


@app.route("/spools/new", methods=["GET", "POST"])
@write_required
def spools_new():
    filament_id = request.args.get("filament_id", type=int)
    # "Adicionar mais iguais": ?from_spool=<id> pré-preenche com os dados de um rolo
    # existente (sem notas, pesagens, data de compra nem status). Id desconhecido = ignora.
    prefill = None
    from_id = request.args.get("from_spool", type=int)
    if request.method == "GET" and from_id:
        src = db.get_spool(from_id)
        if src:
            prefill = {k: src[k] for k in ("filament_id", "spool_model_id", "custom_tare_g",
                                            "nominal_weight_g", "location", "purchase_price")}
            prefill["source_id"] = src["id"]
            filament_id = src["filament_id"]
    if request.method == "POST":
        try:
            # Quantidade: cria N rolos idênticos de uma vez (clamp 1..50).
            try:
                quantity = int(request.form.get("quantity") or 1)
            except ValueError:
                quantity = 1
            quantity = max(1, min(quantity, 50))
            common = dict(
                filament_id=int(request.form["filament_id"]),
                spool_model_id=request.form.get("spool_model_id") or None,
                custom_tare_g=request.form.get("custom_tare_g") or None,
                nominal_weight_g=float(request.form.get("nominal_weight_g") or 1000),
                location=request.form.get("location", "").strip(),
                purchase_date=request.form.get("purchase_date", "").strip(),
                purchase_price=_parse_price(request.form.get("purchase_price", "")),
                notes=request.form.get("notes", "").strip(),
            )
            ids = [db.create_spool(**common) for _ in range(quantity)]
            if quantity == 1:
                flash(t("Rolo cadastrado com sucesso"), "success")
                return redirect(url_for("spools_detail", spool_id=ids[0], queue_prompt="1"))
            # Vários: volta à lista, que oferece a fila de impressão p/ os N (add-all).
            flash(t("{n} rolos cadastrados (SP-{first} a SP-{last})").format(
                n=quantity, first=f"{ids[0]:04d}", last=f"{ids[-1]:04d}"), "success")
            return redirect(url_for("spools_list", created=",".join(str(i) for i in ids)))
        except Exception:
            log.error("spool.create_failed", exc_info=True)
            flash(t("Erro ao processar. Tente novamente."), "danger")
    filaments = _filaments_with_color_display()
    spool_models = db.list_spool_models()
    return render_template("spools/form.html", spool=None,
                           filaments=filaments, spool_models=spool_models,
                           selected_filament_id=filament_id, prefill=prefill,
                           today=date.today().isoformat())


@app.route("/spools/<int:spool_id>")
@login_required
def spools_detail(spool_id):
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    readings = db.list_weight_readings(spool_id=spool_id, limit=10)
    logged_in = True
    in_queue = db.is_in_queue(spool_id)
    queue_prompt = request.args.get("queue_prompt") == "1"
    prev_id, next_id = db.spool_neighbors(spool_id)
    return render_template("spools/detail.html", spool=spool, last_spool_msg=_last_spool_message(spool), readings=readings,
                           logged_in=logged_in, in_queue=in_queue, queue_prompt=queue_prompt,
                           prev_id=prev_id, next_id=next_id)


@app.route("/spools/<int:spool_id>/edit", methods=["GET", "POST"])
@write_required
def spools_edit(spool_id):
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    if request.method == "POST":
        try:
            old_location = spool["location"]
            new_location = request.form.get("location", "").strip()
            db.update_spool(
                spool_id,
                filament_id=int(request.form["filament_id"]),
                spool_model_id=request.form.get("spool_model_id") or None,
                custom_tare_g=request.form.get("custom_tare_g") or None,
                nominal_weight_g=float(request.form.get("nominal_weight_g") or 1000),
                location=new_location,
                purchase_date=request.form.get("purchase_date", "").strip(),
                purchase_price=_parse_price(request.form.get("purchase_price", "")),
                notes=request.form.get("notes", "").strip(),
            )
            flash(t("Rolo atualizado"), "success")
            if old_location != new_location:
                return redirect(url_for("spools_detail", spool_id=spool_id, queue_prompt="1"))
            return redirect(url_for("spools_detail", spool_id=spool_id))
        except Exception:
            log.error("spool.update_failed", spool_id=spool_id, exc_info=True)
            flash(t("Erro ao processar. Tente novamente."), "danger")
    filaments = _filaments_with_color_display()
    spool_models = db.list_spool_models()
    return render_template("spools/form.html", spool=spool,
                           filaments=filaments, spool_models=spool_models,
                           selected_filament_id=spool["filament_id"])


def _record_weighing(spool, raw_gross, notes=""):
    """Validação + gravação de UMA pesagem — fonte única da rota HTML (`spools_weigh`)
    e da JSON usada pelo scanner (`spools_weigh_json`). Devolve (net_g, None) ou
    (None, mensagem). `ValueError` = valor não numérico. Qualquer efeito colateral de
    uma pesagem tem de morar AQUI, senão a tela do scanner e a do formulário divergem."""
    gross = float(raw_gross)
    if not math.isfinite(gross):
        raise ValueError("non-finite weight")
    tare = float(spool["effective_tare_g"])
    if gross < tare:
        return None, t("Peso bruto ({g:.0f}g) menor que tara ({t:.0f}g). Verifique.").format(g=gross, t=tare)
    db.add_weight_reading(
        spool_id=spool["id"],
        gross_weight_g=gross,
        tare_weight_g=tare,
        recorded_by=session.get("username", ""),
        notes=notes,
    )
    return gross - tare, None


@app.route("/spools/<int:spool_id>/weigh", methods=["GET", "POST"])
@write_required
def spools_weigh(spool_id):
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    if request.method == "POST":
        ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"
        try:
            net, err = _record_weighing(spool, request.form["gross_weight_g"],
                                        request.form.get("notes", "").strip())
            if err:
                if ajax:
                    return {"ok": False, "error": err}
                flash(err, "warning")
            else:
                if ajax:
                    nominal = float(spool["nominal_weight_g"] or 1000)
                    pct = min(100, round(net / nominal * 100, 1)) if nominal else 0
                    return {"ok": True, "net_g": round(net), "pct": pct}
                flash(t("Peso registrado: {n:.0f}g de filamento").format(n=net), "success")
                return redirect(url_for("spools_detail", spool_id=spool_id))
        except ValueError:
            log.warning("spool.weigh_invalid_input", exc_info=True)
            if ajax:
                return {"ok": False, "error": "invalid_input"}
            flash(t("Valor inválido"), "danger")
    return render_template("spools/weigh.html", spool=spool)


def _last_spool_message(spool):
    """Warning text when `spool` is ACTIVE and the only active spool of its filament, else ''."""
    if not spool["active"] or db.count_active_spools_of_filament(spool["filament_id"]) != 1:
        return ""
    return t("Este é o último rolo de {name}.").format(name=notify.filament_name(spool))


def _stock_after_finish_msg(spool):
    """Text of the banner after finishing `spool` (out of stock / a single spool left), or ""."""
    left = db.count_active_spools_of_filament(spool["filament_id"])
    name = notify.filament_name(spool)
    if left == 0:
        return t("Esse era o último rolo de {name}. Sem estoque.").format(name=name)
    if left == 1:
        return t("Só resta 1 rolo de {name}.").format(name=name)
    return ""


def _flash_stock_after_finish(spool):
    """Banner after finishing `spool`: out of stock (0 left) or a single spool left (1 left)."""
    text = _stock_after_finish_msg(spool)
    if text:
        flash(text, "warning")


def _spool_scan_payload(spool):
    """Dados do resultado do scanner (modal). Mesma regra da página do rolo
    (`templates/spools/detail.html`): sem pesagem = nominal, tratado como cheio."""
    nominal = float(spool["nominal_weight_g"] or 0)
    net = spool["current_net_g"]
    weighed = net is not None
    remaining = float(net) if weighed else nominal
    pct = min(100, int(remaining / nominal * 100)) if (weighed and nominal > 0) else 100
    hex1 = hexcolor(spool["color_hex"])
    color_name = (spool["color_name"] or "").strip() or (db.classify_color(spool["color_hex"]) or "")
    return {
        "ok": True,
        "last_spool_msg": _last_spool_message(spool),
        "id": spool["id"],
        "code": f"SP-{spool['id']:04d}",
        "active": bool(spool["active"]),
        "material": spool["material"] or "",
        "brand": spool["brand"] or "",
        "family": spool["family"] or "",
        "color_name": color_name,
        "color_hex": hex1,
        "color_hex2": hexcolor(spool["color_hex2"]),
        "translucent": bool(spool["translucent"]),
        "remaining_g": int(remaining),
        "nominal_g": int(nominal),
        "pct": pct,
        "no_tare": not spool["effective_tare_g"],
        "weighed": weighed,
        "last_weighed_at": localdate(spool["last_weighed_at"]) if spool["last_weighed_at"] else "",
    }


@app.route("/spools/<int:spool_id>/summary.json")
def spools_summary_json(spool_id):
    """Resultado do scanner dentro do modal (sem navegar — ver docs/ARMADILHAS.md,
    permissão de câmera no iPhone). Mesmo acesso de `/spools/<id>`: exige login."""
    if "user_id" not in session:
        return jsonify(error="Unauthorized"), 401
    spool = db.get_spool(spool_id)
    if not spool:
        return jsonify(ok=False, error="not_found"), 404
    return jsonify(_spool_scan_payload(spool))


@app.route("/spools/<int:spool_id>/weigh.json", methods=["POST"])
@write_required
def spools_weigh_json(spool_id):
    """Pesagem do scanner (fetch). Mesma validação e gravação de `spools_weigh`."""
    spool = db.get_spool(spool_id)
    if not spool:
        return jsonify(ok=False, error="not_found"), 404
    data = request.get_json(silent=True) or {}
    try:
        net, err = _record_weighing(spool, data.get("gross_weight_g"))
    except (TypeError, ValueError):
        return jsonify(ok=False, error=t("Valor inválido")), 400
    if err:
        return jsonify(ok=False, error=err), 422
    return jsonify(_spool_scan_payload(db.get_spool(spool_id)))


@app.route("/spools/<int:spool_id>/finish.json", methods=["POST"])
@write_required
def spools_finish_json(spool_id):
    """Finaliza o rolo pelo scanner (fetch). CSRF global (CSRFProtect); o header
    X-CSRFToken vem de static/csrf.js, igual a `weigh.json`."""
    spool = db.get_spool(spool_id)
    if not spool:
        return jsonify(ok=False, error="not_found"), 404
    if not spool["active"]:
        return jsonify(ok=False, error=t("Rolo já finalizado")), 409
    db.deactivate_spool(spool_id)
    finished = db.get_spool(spool_id)
    payload = _spool_scan_payload(finished)
    payload["stock_msg"] = _stock_after_finish_msg(finished)
    return jsonify(payload)


@app.route("/spools/<int:spool_id>/deactivate", methods=["POST"])
@write_required
def spools_deactivate(spool_id):
    if not db.get_spool(spool_id):
        abort(404)
    db.deactivate_spool(spool_id)
    flash(t("Rolo marcado como finalizado"), "success")
    finished = db.get_spool(spool_id)
    if finished:
        _flash_stock_after_finish(finished)
    if request.form.get("return_to") == "detail":
        return redirect(url_for("spools_detail", spool_id=spool_id))
    return redirect(_safe_next(request.form.get("next"), url_for("spools_list")))


@app.route("/spools/deactivate-bulk", methods=["POST"])
@write_required
def spools_deactivate_bulk():
    """Finaliza vários rolos de uma vez (linha de grupo). Ignora ids inexistentes/já finalizados."""
    done = 0
    touched = {}
    for raw in request.form.getlist("ids"):
        if not raw.isdigit():
            continue
        spool = db.get_spool(int(raw))
        if spool and spool["active"]:
            db.deactivate_spool(spool["id"])
            touched.setdefault(spool["filament_id"], spool["id"])
            done += 1
    flash(t("{n} rolos finalizados").format(n=done), "success")
    for sid in touched.values():
        _flash_stock_after_finish(db.get_spool(sid))
    return redirect(_safe_next(request.form.get("next"), url_for("spools_list")))


@app.route("/spools/<int:spool_id>/delete", methods=["POST"])
@admin_required
def spools_delete(spool_id):
    """Exclusão permanente (só admin) — apaga o rolo e todo o histórico."""
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    db.delete_spool(spool_id)
    log.info("spool.deleted", spool_id=spool_id, by=session.get("username", ""))
    flash(t("Rolo SP-{code} excluído").format(code=f"{spool_id:04d}"), "success")
    return redirect(url_for("spools_list"))


@app.route("/spools/<int:spool_id>/label.pdf")
@login_required
def spool_label_pdf(spool_id):
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    base_url = public_base_url()
    w = float(db.get_setting("label_width_mm", "60"))
    h = float(db.get_setting("label_height_mm", "40"))
    pdf_bytes = lbl.generate_label_pdf(_label_spool(spool), base_url, w, h)
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": f"inline; filename=spool-{spool_id}.pdf"},
    )


@app.route("/spools/<int:spool_id>/label.png")
@login_required
def spool_label_png(spool_id):
    """Bitmap 1-bit da etiqueta para impressão térmica direta (Niimbot)."""
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    base_url = public_base_url()
    size_key = request.args.get("size") or db.get_setting("niimbot_label_size", reg.DEFAULT_SIZE)
    size = reg.get_size(size_key)
    png_bytes = lbl.generate_label_png(_label_spool(spool), base_url, size["w_px"], size["h_px"])
    return Response(png_bytes, mimetype="image/png")


@app.route("/spools/<int:spool_id>/qr.png")
@login_required
def spool_qr_png(spool_id):
    """QR isolado (PNG) apontando para a página do spool — usado no modal do
    inventário. Mesma URL codificada na etiqueta."""
    spool = db.get_spool(spool_id)
    if not spool:
        abort(404)
    base_url = public_base_url()
    url = f"{base_url.rstrip('/')}/spools/{spool_id}"
    buf = io.BytesIO()
    lbl._make_qr_image(url).save(buf, format="PNG")
    return Response(buf.getvalue(), mimetype="image/png")


@app.route("/api/niimbot/registry")
@login_required
def niimbot_registry():
    """Modelos + tamanhos (físicos e concretos) + seleção + textos i18n (p/ niimbot.js).

    O cliente escolhe só o tamanho físico; ao imprimir, identifica a impressora e
    resolve internamente o modelo (por `id`/`task`) e a variante de pixel (mesmo
    tamanho físico, DPI da impressora). `i18n` traz as mensagens já no idioma da
    sessão — o driver vendorado é só em inglês, então a tradução mora aqui."""
    return jsonify({
        "models": reg.PRINTER_MODELS,             # modelos (p/ resolução interna)
        "families": reg.PRINTER_FAMILIES,         # famílias (item do seletor; B1+B1 Pro juntas)
        "sizes": reg.LABEL_SIZES,                 # variantes concretas (p/ resolução interna)
        "size_model": reg.SIZE_MODEL,             # variante de tamanho -> modelo dono (desambigua DPI igual)
        "physical_sizes": reg.PHYSICAL_SIZES,     # tamanhos físicos (p/ o dropdown)
        "selected_family": db.get_setting("niimbot_printer_family", reg.DEFAULT_FAMILY),
        "selected_size": db.get_setting("niimbot_label_size", reg.DEFAULT_PHYSICAL_SIZE),
        "i18n": {
            "identifying": t("identificando impressora…"),
            "printing": t("imprimindo…"),
            "printed": t("Impresso"),
            "no_printer": t("Nenhuma impressora selecionada."),
            "failed": t("Falha na impressão."),
            "unsupported": t("Use Chrome ou Edge em HTTPS para imprimir direto na Niimbot."),
            "unrecognized": t("Impressora não reconhecida ({printer}). Atualize o app ou reporte."),
        },
    })


# ── Pesagem rápida ───────────────────────────────────────────────────────────

@app.route("/weigh", methods=["GET", "POST"])
@write_required
def quick_weigh():
    if request.method == "POST":
        code = request.form.get("spool_code", "").strip()
        m = re.search(r'\d+', code)
        if not m:
            flash(t("Código de rolo inválido"), "danger")
            return render_template("spools/weigh_quick.html")
        spool_id = int(m.group())
        spool = db.get_spool(spool_id)
        if not spool:
            flash(t("Rolo SP-{code} não encontrado").format(code=f"{spool_id:04d}"), "danger")
            return render_template("spools/weigh_quick.html")
        try:
            gross = float(request.form.get("gross_weight_g", "").replace(",", "."))
        except ValueError:
            flash(t("Peso bruto inválido"), "danger")
            return render_template("spools/weigh_quick.html")
        tare = float(spool["effective_tare_g"])
        if gross < tare:
            flash(t("Peso bruto ({g:.0f}g) menor que tara ({t:.0f}g). Verifique.").format(g=gross, t=tare), "warning")
        else:
            db.add_weight_reading(spool_id, gross, tare, recorded_by=session.get("username", ""))
            net = gross - tare
            flash(t("SP-{code} — {n:.0f}g de filamento (bruto {g:.0f}g − tara {t:.0f}g)").format(
                code=f"{spool_id:04d}", n=net, g=gross, t=tare), "success")
        return redirect(url_for("quick_weigh"))
    return render_template("spools/weigh_quick.html")

"""In-app help: the /help index and topic pages, the "?" popovers and the missing-tare warning."""
import ast
import glob
import re
from html import unescape

import help_content
import translations as i18n

SECTIONS = ["getting-started", "weighing", "labels", "stock", "troubleshooting", "glossary"]


def _spool(db, custom_tare_g=None, spool_model_id=None):
    fid = db.create_filament("MarcaTeste", "PLA", "Basic", "#ff0000")
    sid = db.create_spool(
        filament_id=fid, spool_model_id=spool_model_id, custom_tare_g=custom_tare_g,
        nominal_weight_g=1000.0, location="", purchase_date="", purchase_price=None, notes="",
    )
    return fid, sid


def _ids(client):
    html = client.get("/help").get_data(as_text=True)
    return set(re.findall(r'\sid="([\w-]+)"', html))


def test_help_requires_login(client):
    resp = client.get("/help")
    assert resp.status_code == 302 and "/login" in resp.headers["Location"]


def test_help_sections_in_every_language(auth_client):
    for lang in ("pt", "en", "es"):
        auth_client.get(f"/lang/{lang}")
        resp = auth_client.get("/help")
        assert resp.status_code == 200
        ids = set(re.findall(r'\sid="([\w-]+)"', resp.get_data(as_text=True)))
        assert set(SECTIONS + ["admin", "helpSearch"]) <= ids, lang


def test_help_for_viewer_has_no_admin_section(viewer_client):
    resp = viewer_client.get("/help")
    assert resp.status_code == 200
    ids = _ids(viewer_client)
    assert set(SECTIONS) <= ids
    assert "admin" not in ids


def test_help_lists_printers_from_the_registry(auth_client):
    import niimbot_registry as reg
    html = auth_client.get("/help/labels").get_data(as_text=True)
    for model in reg.PRINTER_MODELS.values():
        assert model["label"] in html
    assert "{printers}" not in html


def test_every_help_string_is_translated():
    """Literal _() keys of the help templates exist in EN and ES."""
    for path in ("templates/help.html", "templates/help_topic.html", "templates/_help.html",
                 "help_content.py"):
        keys = re.findall(r"_\('([^']*)'\)", open(path, encoding="utf-8").read())
        assert keys
        for key in keys:
            assert key in i18n._EN and key in i18n._ES, key
    assert set(i18n._EN) == set(i18n._ES)


def test_every_help_anchor_exists(auth_client):
    """Targets named in the templates, so pages that need data are covered too."""
    anchors = set()
    for path in glob.glob("templates/**/*.html", recursive=True):
        src = open(path, encoding="utf-8").read()
        anchors |= set(re.findall(r"help_link\('([\w-]+)'\)", src))
        anchors |= set(re.findall(r"help_btn\(.*, '([\w-]+)'(?:, up=True)?\) \}\}", src))
    assert {"tare", "gross-weight", "weigh", "label-queue", "qr-scan"} <= anchors
    for anchor in anchors:
        topic, is_question = help_content.topic_of(anchor)
        assert topic, anchor
        resp = auth_client.get(f"/help/{topic}")
        assert resp.status_code == 200, anchor
        if is_question:
            assert f'id="{anchor}"' in resp.get_data(as_text=True), anchor


def test_field_help_is_a_plain_button_outside_the_label(auth_client, db):
    fid, sid = _spool(db)
    mid = db.list_spool_models()[0]["id"] if db.list_spool_models() else None
    urls = ["/spools/new", "/filaments/new", f"/spools/{sid}/weigh", "/weigh", "/spool-models/new",
            "/admin/settings", "/admin/integrations", "/admin/users", "/account/notifications"]
    if mid:
        urls.append(f"/spool-models/{mid}/edit")
    for url in urls:
        resp = auth_client.get(url)
        assert resp.status_code == 200, url
        html = resp.get_data(as_text=True)
        buttons = re.findall(r'<button[^>]*class="sc-help"[^>]*>', html)
        assert buttons, url
        assert all('type="button"' in b and "aria-label=" in b for b in buttons), url
        for label in re.findall(r"<label\b.*?</label>", html, re.S):
            assert "sc-help" not in label, url


def _warning_classes(html, element_id):
    m = re.search(r'class="([^"]*)" id="%s"' % element_id, html)
    return m.group(1).split() if m else None


def test_missing_tare_warning(auth_client, db):
    _, bare = _spool(db)
    _, custom = _spool(db, custom_tare_g=180.0)
    db.create_spool_model("Model 250", 250.0)
    model_id = db.list_spool_models()[0]["id"]
    _, modelled = _spool(db, spool_model_id=model_id)

    for sid, expected in ((bare, True), (custom, False), (modelled, False)):
        form = auth_client.get(f"/spools/{sid}/edit").get_data(as_text=True)
        assert ("d-none" not in _warning_classes(form, "tareWarning")) is expected, sid
        weigh = auth_client.get(f"/spools/{sid}/weigh").get_data(as_text=True)
        assert ('id="tareWarning"' in weigh) is expected, sid
        data = auth_client.get(f"/spools/{sid}/summary.json").get_json()
        assert data["no_tare"] is expected, sid

    # A new spool with no filament chosen yet has nothing to warn about.
    new = auth_client.get("/spools/new").get_data(as_text=True)
    assert "d-none" in _warning_classes(new, "tareWarning")


def test_users_page_shows_translated_role_names(auth_client, viewer_client):
    html = auth_client.get("/admin/users").get_data(as_text=True)
    assert "Somente leitura</span>" in html and "Administrador</span>" in html
    assert 'value="viewer"' in html and 'value="admin"' in html


def test_settings_keeps_the_printer_family(auth_client, db):
    html = auth_client.get("/admin/settings").get_data(as_text=True)
    m = re.search(r'<input type="hidden" name="niimbot_printer_family" value="(\w+)">', html)
    assert m
    auth_client.post("/admin/settings", data={"niimbot_printer_family": m.group(1)})
    assert db.get_setting("niimbot_printer_family") == m.group(1)


def test_top_bar_has_an_always_visible_help_link(auth_client, viewer_client):
    for client in (auth_client, viewer_client):
        html = client.get("/").get_data(as_text=True)
        bar = html.split('id="navMenu"')[0]  # outside the collapsed menu
        link = re.search(r'<a [^>]*id="helpNavBtn"[^>]*>', bar)
        assert link
        assert 'href="/help"' in link.group(0) and 'aria-label="Ajuda"' in link.group(0)
        assert "target=" not in link.group(0)


def test_gross_weight_help_opens_upward(auth_client, db):
    _, sid = _spool(db)
    for url in (f"/spools/{sid}/weigh", "/weigh"):
        html = auth_client.get(url).get_data(as_text=True)
        assert re.search(r'<button[^>]*data-sc-help-up', html), url


def _ui_keys():
    """Literal keys passed to _() in templates and to t() in Python."""
    call = re.compile(r'''(?<![\w.])(?:_|t)\(\s*('(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*")''')
    paths = (glob.glob("templates/**/*.html", recursive=True)
             + glob.glob("*.py") + glob.glob("routes/*.py"))
    keys = set()
    for path in paths:
        if path == "translations.py":
            continue
        with open(path, encoding="utf-8") as fh:
            keys |= {ast.literal_eval(m.group(1)) for m in call.finditer(fh.read())}
    return keys


def test_every_ui_string_is_translated():
    keys = _ui_keys()
    assert len(keys) > 300
    for table in (i18n._EN, i18n._ES):
        assert sorted(keys - set(table)) == []


def test_help_quotes_the_labels_as_they_appear_on_screen():
    """A button or menu named in quotes must read like its label in that language."""
    keys = _ui_keys()
    wrong = []
    for pt, en, es in i18n._HELP:
        for label in set(re.findall("“([^”]+)”", pt)) & keys:
            for text, table in ((en, i18n._EN), (es, i18n._ES)):
                if f"“{table[label]}”" not in text:
                    wrong.append((label, table[label], text))
    assert wrong == []


TOPIC_IDS = [t["id"] for t in help_content.TOPICS]
ADMIN_QUESTIONS = next(t for t in help_content.TOPICS if t["id"] == "admin")["questions"]


def _page(client, url):
    resp = client.get(url)
    assert resp.status_code == 200, url
    return resp.get_data(as_text=True)


def _help_hrefs(html):
    return set(re.findall(r'href="(/help[^"]*)"', html))


def _assert_links_resolve(client, hrefs):
    pages = {}
    for href in hrefs:
        url, _, anchor = href.partition("#")
        if url not in pages:
            pages[url] = _page(client, url)
        if anchor:
            assert f'id="{anchor}"' in pages[url], href


def test_every_topic_page_and_link_in_every_language(auth_client, viewer_client):
    for client, topics in ((auth_client, TOPIC_IDS),
                           (viewer_client, [t for t in TOPIC_IDS if t != "admin"])):
        for lang in ("pt", "en", "es"):
            client.get(f"/lang/{lang}")
            home = _page(client, "/help")
            hrefs = _help_hrefs(home)
            assert {f"/help/{t}" for t in topics} <= hrefs
            for topic in help_content.TOPICS:
                if topic["id"] not in topics:
                    continue
                page = _page(client, f"/help/{topic['id']}")
                for q in topic["questions"]:
                    assert f'id="{q["id"]}"' in page, (lang, q["id"])
                    assert f"/help/{topic['id']}#{q['id']}" in hrefs, (lang, q["id"])
                hrefs_of_page = _help_hrefs(page)
                _assert_links_resolve(client, hrefs_of_page)
            _assert_links_resolve(client, hrefs)


def test_home_has_no_answers_but_searches_their_text(auth_client):
    html = _page(auth_client, "/help")
    assert "sc-help-q " not in html and "<p>" not in html.split('id="helpIndex"')[1]
    texts = re.findall(r'data-text="([^"]*)"', html)
    assert len(texts) == sum(len(t["questions"]) for t in help_content.TOPICS)
    assert any("a balança marca 1.180 g" in unescape(text) for text in texts)


def test_viewer_gets_nothing_from_the_admin_topic(viewer_client):
    assert viewer_client.get("/help/admin").status_code == 403
    pages = [_page(viewer_client, "/help")]
    pages += [_page(viewer_client, f"/help/{t}") for t in TOPIC_IDS if t != "admin"]
    for html in pages:
        html = unescape(html)
        assert "/help/admin" not in html
        for q in ADMIN_QUESTIONS:
            assert q["title"] not in html, q["id"]
            for kind, value in q["blocks"]:
                for text in ([value] if kind == "p" else value):
                    assert text not in html, q["id"]


def test_unknown_topic_is_404(auth_client):
    for url in ("/help/nope", "/help/tare"):   # a question id is not a topic
        assert auth_client.get(url).status_code == 404, url


def test_topic_page_requires_login(client):
    resp = client.get("/help/weighing")
    assert resp.status_code == 302 and "/login" in resp.headers["Location"]


def test_help_works_in_demo_mode(app_module, auth_client, monkeypatch):
    monkeypatch.setattr(app_module, "DEMO_MODE", True)
    for url in ["/help"] + [f"/help/{t}" for t in TOPIC_IDS]:
        assert auth_client.get(url).status_code == 200, url


def test_glossary_terms_are_linked_in_every_language(auth_client):
    for key, (term, words) in help_content.TERM_LINKS.items():
        for lang in ("pt", "en", "es"):
            text = key if lang == "pt" else i18n.get_translator(lang)(key)
            assert words[lang].lower() in text.lower(), (lang, term)
            assert any(key in ([v] if k == "p" else v) for t in help_content.TOPICS
                       for q in t["questions"] for k, v in q["blocks"]), term
        topic, _ = help_content.topic_of(term)
        assert topic == "glossary"
    html = _page(auth_client, "/help/weighing")
    assert 'href="/help/glossary#term-empty-spool">carretel vazio</a>' in html

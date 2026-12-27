# Armadilhas

Código: nenhum — é um índice de pegadinhas do projeto inteiro; cada entrada aponta o
`arquivo:linha` da sua. Uma linha por armadilha, **no mesmo commit do fix**.

🔥 = já cobrou custo (o custo está escrito). Sem marca = confirmada no código, ainda não
mordeu.

---

- 🔥 **Handler inline (`onclick=`, `onchange=`...) é bloqueado em silêncio pelo CSP com nonce.**
  `script-src 'self' 'nonce-…'` (`app.py:315`) barra todo atributo `on*=` (diretiva
  `script-src-attr`); o clique não faz nada e não há erro na página. Use `addEventListener`
  em `<script nonce>` ou em `static/spool.js` (`data-sc-confirm`, `data-sc-print`); não afrouxe
  o CSP. **Custo:** botão "Pesar" de `/spools` morto em produção até a v1.39.17; os botões
  Imprimir dos 6 relatórios e o `stopPropagation` das células de ação (`.sc-stack-actions`
  em rolos/filamentos) estavam mortos pelo mesmo motivo. O teste
  `tests/test_no_inline_handlers.py` trava a regressão nas páginas renderizadas.

- 🔥 **Página velha depois de um update, mesmo com `Cache-Control: no-cache`.** Restauração de
  aba no celular e bfcache não refazem a requisição, então o `no-cache` do HTML (`app.py`,
  bloco "Cache" do `after_request`) não ajuda. O conserto é a checagem no cliente
  (`static/version-check.js`, `data-app-version` em `templates/base.html:25`, comparado com
  `/health`). **Custo:** o celular do dono mostrava v1.39.15 com o servidor na v1.39.22.

- 🔥 **`.text-dark` NÃO significa texto escuro aqui.** `static/spool.css:543` remapeia para
  `var(--sc-text)` (claro no tema escuro). Superfície amarela tem regra própria
  (`.card.bg-warning, .card-header.bg-warning` no `spool.css`, perto de `.badge.bg-warning`).
  **Custo:** a primeira tentativa da v1.39.22 pôs `text-dark` nos cards amarelos e continuou
  ilegível; só uma checagem no navegador pegou.

- 🔥 **`update-lxc.sh` roda da cópia instalada, que ele mesmo atualiza.** Uma mudança no
  script só vale a partir do deploy **seguinte** (`deploy/update-lxc.sh`, passo do
  `git archive`). **Custo:** LXC atualizada com script antigo entra em crash loop por
  módulo faltando; recuperação exige rodar o script direto de um clone, não da cópia
  instalada em `/opt/spool-control/deploy/`.

- 🔥 **Reverter uma feature e reusar o número de versão gera colisão.** A v1.37.0 foi
  publicada, revertida (`c064b61` → `80490e9`) e o **mesmo número** foi reusado para uma
  entrega diferente (`f169c8e`, "excluir rolo + cadastro em lote"), enquanto a feature
  original seguia carimbando `VERSION=1.37.0` fora da `main`. **Custo:** um número
  designou duas entregas diferentes por ~1 mês, e a auditoria de 2026-07-19 teve de
  renumerar. Depois de reverter, **queime o número** — não o recicle.
  **Irmãs — quem mais consome o número da versão:** `app.py` (`APP_VERSION` e
  `current_version()`, que relê do disco), `deploy/update-lxc.sh` (grava o status do
  deploy), `GET /health` (campo `version`) e as tags `vX.Y.Z`. Um número reusado aparece
  errado nos cinco.

- 🔥 **`<form>` dentro de `<form>` não dá erro — o navegador descarta o de dentro.** HTML5
  proíbe form aninhado; o parser joga fora a tag interna e o `<button type="submit">` dela
  passa a pertencer ao form **externo**. O botão então submete a rota errada, e o
  `data-sc-confirm` (lido de `e.target` em `static/spool.js:24`) nunca dispara, porque o
  form que carregava o atributo não existe no DOM. Nada falha visivelmente: o POST retorna
  200 e um flash de sucesso — **do outro form**. **Custo:** "Finalizar Spool" e "Remover
  filamento" nunca funcionaram a partir das telas de edição; o usuário via "Rolo
  atualizado" e o rolo continuava ativo. Corrigido na v1.38.6
  (`templates/spools/form.html`, `templates/filaments/form.html`) tirando o form de ação
  de dentro do form de edição e ligando o botão pelo atributo HTML5 `form="<id>"`.
  **Irmãs — quem mais pode ter o buraco:** qualquer botão de ação (finalizar, remover,
  enfileirar) colocado no rodapé de uma tela de edição. Os dois casos do projeto eram os
  únicos, e `tests/test_nested_form.py` agora falha se aparecer um terceiro. O padrão
  correto está em `templates/spools/list.html:106`, onde o form é irmão, não aninhado.
  **Teste de rota não pega isto** — as rotas sempre estiveram certas; quem quebrava era o
  HTML renderizado.

- 🔥 **Asset estático sem carimbo na URL não chega ao navegador depois do deploy.** O
  servidor publica o `spool.js`/`spool.css` novo e o navegador continua executando o que
  já tem em cache — a URL não mudou, então ele nem pergunta. Nada falha: a página abre
  200, sem erro no console, só com o comportamento antigo. **Custo:** um cliente testou
  uma modificação **já publicada**, viu o comportamento velho e concluiu que a entrega não
  funcionava. Corrigido na v1.38.7 (`app.py:286`, `@app.url_defaults`) carimbando
  `?v=<sha256[:8] do conteúdo>` em todo `url_for('static', …)` — hash do **conteúdo**, não
  a versão do app, porque o deploy por `git archive | tar` troca o mtime de todo arquivo a
  cada release e `static/brands/` muda **sem** bump de versão.
  **A outra metade do buraco — e sozinha ela anula o resto:** o HTML precisa sair com
  `Cache-Control: no-cache` (`app.py:330-336`), porque é ele que carrega as URLs
  carimbadas; HTML em cache heurístico entrega os carimbos velhos e o mecanismo inteiro
  vira decoração. **Irmãs — quem mais depende de o cliente reler algo:** `GET /health`
  (o campo `version` é o jeito externo de confirmar o deploy) e a resposta com a chave de
  API (`routes/integrations.py:61`), que define `no-store` de propósito — o
  `set_security_headers` não sobrescreve `Cache-Control` já definido, e
  `tests/test_cache_busting.py` falha se alguém quebrar isso.

- **`git describe --tags` é relativo ao HEAD e mente numa branch atrasada.** Numa branch
  que não contém as tags recentes ele devolve uma tag antiga como se fosse a última. Use
  `git tag --sort=-v:refname | head -1`. Confirmado na auditoria de 2026-07-19: `describe`
  devolveu `v1.36.0` com `v1.38.2` já publicada.
- **Tag com sufixo (`v1.39.20-beta.1`, `-rc1`) vira atualização para TODAS as instalações.**
  O `update-lxc.sh --latest-release` (`deploy/update-lxc.sh:83-87`), usado pelo botão de
  `/admin/update`, pelo comando `update` e pelo reset da demo, instala a **maior tag `v*`**
  por `--sort=-v:refname`, sem distinguir pré-release, e uma tag com sufixo ordena acima
  da estável anterior. A detecção de versão nova usa outra fonte (`app.py:438`,
  `releases/latest`, que ignora pré-release), então o painel diria "você está na última" e o
  botão instalaria a beta mesmo assim. Não existe canal beta (decisão do dono, 2026-10-13):
  só publique tag `vX.Y.Z` pronta para todos.
  **Irmãs — outras leituras de "última versão" que podem divergir:** o `VERSION` do
  checkout atual, `git show origin/main:VERSION`, e a release resolvida no servidor por
  `update-lxc.sh --latest-release` (que consulta o GitHub, não o clone local).

- **`--preload` no gunicorn é obrigatório.** Sem ele, dois workers correm no bootstrap e
  dá race condition. Ver `deploy/gunicorn.conf.py`.

- **`bi-balance-scale` não existe no Bootstrap Icons (conferido até 1.13.2).** Usar a classe CSS
  `icon-scale` (`static/icon-scale.svg`). Ícone inexistente some sem erro no console.

- **Botão `disabled` não dispara mouse events**, então tooltip nele não aparece. Envolver
  em `<span data-bs-toggle="tooltip">`.

- **Window function em SQL (`LAG`, `OVER`) quebra em instalação com SQLite antigo.** Elas
  só existem a partir do SQLite 3.25 (2018), e a versão vem do sistema de cada
  instalação — há instalações de terceiros que não controlamos. Não é erro de sintaxe no
  desenvolvimento, é `OperationalError` em produção alheia. Onde a alternativa é um laço
  de algumas centenas de linhas, calcule em Python: `database.py:consumption_report()`
  percorre as pesagens ordenadas em vez de usar `LAG` justamente por isso.
  **Irmãs — o mesmo cuidado vale para** qualquer recurso de SQLite recente: `CTE`
  recursiva (3.8.3), `UPSERT`/`ON CONFLICT` (3.24), `RETURNING` (3.35), `JSON` (3.38 sem
  a extensão). As queries atuais ficam em `WITH ... AS` simples e `GROUP BY`, que são
  antigos e seguros.

- 🔥 **Rótulo de valor vazio nascido na camada de dados não tem como ser traduzido.**
  `database.py` carimbava o texto pronto — `COALESCE(NULLIF(s.location,''), '(sem local)')`
  em `report_by_location()` e o parâmetro `fallback` de `_breakdown()` em
  `consumption_report()`. Como a tradução é lookup de string **no template**, o rótulo
  chegava pronto e passava direto: quem usava o app em inglês ou espanhol via português no
  meio da tela. *Custo real: `(sem local)` ficou assim por várias versões e `(sem marca)` /
  `(sem material)` chegaram a produção na v1.39.0; corrigido na v1.39.1.* A camada de dados
  devolve **string vazia**; quem decide o rótulo é o template
  (`templates/reports/by_location.html:19`, `templates/reports/consumption.html:97-98,112`).
  Brinde: `GET /api/stock` parou de devolver rótulo de tela em JSON lido por máquina.
  **A cilada do conserto — nunca aplique `_()` a valor vindo do banco.** `{{ _(r.name) }}`
  traduziria uma marca de verdade chamada "Preço" para "Price". O `_()` só pode envolver o
  **literal**, e só no ramo vazio: `{{ r.name if r.name else _('(sem marca)') }}`. Coberto
  por `tests/test_reports.py::test_real_location_matching_a_translation_key_is_never_translated`.
  **Irmãs — os `_()` sobre variável que SOBRARAM são legítimos e devem continuar:**
  `templates/reports/stats.html:12` e `templates/spools/list.html:10` traduzem a família de
  cor, um **vocabulário fechado** gerado pelo próprio app (`database.py:classify_color`,
  "Preto"/"Branco"/"Cinza"/…), não texto digitado pelo usuário. A regra não é "nunca `_()`
  em variável", é "nunca `_()` em dado livre do usuário".

- **`static/brands/` e `spool.env` não estão no git** — o primeiro é gerado por
  `deploy/seed_brands.py` no servidor, o segundo na instalação. O deploy por
  `git archive` **não os apaga**, mas um clone limpo não os tem.

- 🔥 **`/admin/update` busca notas de release no GitHub NA HORA de renderizar — inclusive
  em teste.** `current_release_notes()` (`app.py:603`) baixa o `CHANGELOG.md` cru da tag da
  própria versão instalada via `raw.githubusercontent.com`; os irmãos
  `latest_release_notes()` (`app.py:490`) e `cumulative_release_notes()` (`app.py:553`)
  fazem o mesmo para a última release/histórico acumulado. Um teste que faz
  `GET /admin/update` sem stubar essas três funções toca a rede de verdade e depende do
  estado do GitHub — e um `assert "texto" not in resp.data` que varre a página inteira
  pode casar por coincidência com o Markdown real dessas notas. **Custo:** CI verde no PR
  (a tag `v1.39.3` ainda não existia, o fetch falhou fail-open) e vermelho no push pra
  `main` minutos depois (a tag passou a existir, e o CHANGELOG real da própria versão
  continha a string "(auto)" que o teste `test_update_page_shows_no_auto_suffix_after_manual_refresh`
  garantia ausente na página inteira). Fix: `tests/test_spoolmandb_refresh.py` agora
  stuba `_changelog_md` e fixa `_release_cache` como "já verificado" (`_stub_release_check`)
  e escopa o assert de "(auto)" à linha "Última atualização" do card do catálogo
  (`_catalog_last_update_row`, ancorada em `templates/admin/update.html:116-121`) em vez da
  página inteira. Padrão de stub já usado em `tests/test_update_check.py` e
  `tests/test_ui_v138.py` — mantenha-o ao adicionar novo teste que renderize
  `/admin/update`.

- 🔥 **No iPhone a permissão de câmera vale por DOCUMENTO aberto, não pelo site: o scanner nunca
  pode navegar entre leituras e tem de reaproveitar o `MediaStream`.** Carregar outra página (ou,
  no app da tela de início, até mudar o hash — WebKit 215884) e chamar `getUserMedia` de novo
  pergunta de novo. `static/qr-scan.js` mostra o rolo e a pesagem dentro do modal
  (`/spools/<id>/summary.json`, `/spools/<id>/weigh.json`), pede a câmera uma vez (`acquireStream`),
  fecha o modal só pausando a decodificação e solta as tracks apenas no `pagehide`. Custo: o dono
  reautorizou a câmera a cada pesagem; a tentativa da 1.39.25 (service worker) não resolveu.
  Fonte: orientação da sessão do fup + bug WebKit 215884. Qualquer fluxo novo com câmera segue a
  mesma regra (uma página, um stream).
- **`static/sw.js` não faz a permissão de câmera persistir** (a nota da 1.39.25 que dizia isso
  estava errada). Ele continua registrado em `static/spool.js` (caminho fixo `/static/sw.js` —
  nunca `url_for`, o `?v=` mudaria a URL do worker a cada deploy) porque o push precisa dele.
  O worker **tem de pular o que não é GET**: o WebKit perde o corpo de um POST multipart
  reemitido por worker (o restore de `/admin/backup` sobe um zip).
- **Asset referenciado de dentro do CSS não recebe o `?v=<hash>` automático.** O
  carimbo de cache do `app.py` só vale para `url_for('static', ...)`; o
  `url('/static/icon-scale.svg?v=2')` em `static/spool.css:537-538` é fixo, e com o
  `?v=` o arquivo passa a sair com cache imutável de um ano. Mudou o SVG (ou qualquer
  asset chamado por `url()` no CSS)? **Suba o `?v=` na mão**, senão o navegador segue
  mostrando o desenho antigo. `tests/test_spools_grouped.py` só garante que o `?v=`
  existe, não que foi incrementado.

- **`Image.open(...)` sem `formats=` abre qualquer formato do Pillow.** Em bytes que vêm de fora (logo baixado, upload), isso expõe TODOS os decodificadores (TIFF, GIF, PSD...) a um servidor remoto. Passe `formats=labels.LOGO_FORMATS` e valide com `labels.is_valid_logo()` antes de gravar (`app.py` `_fetch_brand_logo`, `routes/admin.py` upload, `labels.py`).

- 🔥 **Dependência transitiva sem piso nunca sobe no servidor, e o Dependabot não a enxerga.** O
  update roda `pip install -r` (`deploy/update-lxc.sh:112`), que mantém o que já satisfaz o piso.
  Toda transitiva de runtime tem piso em `requirements.txt`, e `.github/workflows/audit.yml`
  audita os **pisos** (`--resolution lowest`): resolver a versão mais nova daria verde com o
  servidor vulnerável. **Custo:** servidores podiam seguir em `pyasn1` 0.6.4 (4 CVEs altas de DoS)
  até a v1.41.3.

"""Content of the in-app help (/help): one structure for the index, the topic pages and the search.

Strings are the PT keys of translations.py; ``_`` only marks them (tests read the literals).
Topic, question and term ids are language-neutral and stable: links depend on them.
"""

from markupsafe import Markup, escape


def _(s):
    return s


TOPICS = (
    {
        "id": "getting-started",
        "title": _('Primeiros passos'),
        "questions": (
        {
            "id": "start",
            "title": _('Por onde eu começo?'),
            "blocks": (
                ("p", _('Cadastre primeiro o filamento (o produto) e depois o rolo (cada unidade que você comprou). Para cadastrar, o seu usuário precisa ser Administrador.')),
                ("ol", (
                    _('No menu, toque em “Filamentos” e depois no botão verde “Filamento”, com o sinal +. No celular, o menu abre no botão de três riscos, no alto.'),
                    _('Preencha “Material” (o tipo de plástico, como PLA ou PETG), “Marca” e “Família” (a linha do produto, como Basic) e toque em “Salvar”.'),
                    _('Quando o sistema perguntar se quer cadastrar um rolo, toque em “Sim, cadastrar rolo”.'),
                    _('Confira o “Peso da embalagem (g)”, escolha o carretel vazio se ele estiver na lista e toque em “Salvar”.'),
                    _('O sistema pergunta se quer pôr o rolo na fila de etiquetas. Toque em “Sim, adicionar” se for imprimir a etiqueta.'),
                )),
            ),
        },
        {
            "id": "difference",
            "title": _('Qual é a diferença entre filamento, rolo e carretel?'),
            "blocks": (
                ("p", _('Filamento é o produto, por exemplo “PLA preto da marca X”. Rolo é cada unidade que você comprou desse produto, com um código próprio, como SP-0001. Carretel é só a roda vazia, sem o fio.')),
            ),
        },
        {
            "id": "add-filament",
            "title": _('Minha marca ou meu material não está na lista. E agora?'),
            "blocks": (
                ("p", _('Pode digitar: os campos “Marca” e “Material” aceitam um nome novo.')),
                ("p", _('Você também pode tocar em “Importar do catálogo”, no alto da tela de novo filamento, procurar pela marca ou pela cor e tocar no resultado. Confira os campos e toque em “Salvar”.')),
            ),
        },
        {
            "id": "add-spool",
            "title": _('Como cadastro mais um rolo de um filamento que já existe?'),
            "blocks": (
                ("p", _('Na tela “Rolos”, toque no botão verde “Rolo”, com o sinal +, escolha o filamento e toque em “Salvar”.')),
            ),
        },
        {
            "id": "many-spools",
            "title": _('Comprei 5 rolos iguais. Preciso cadastrar um por um?'),
            "blocks": (
                ("p", _('Não. No campo “Quantidade” da tela de novo rolo, escreva 5 (o máximo é 50). Cada um ganha o seu próprio código.')),
                ("p", _('Se o rolo já está cadastrado, abra a página dele e toque em “Adicionar mais iguais”.')),
            ),
        },
        ),
    },
    {
        "id": "weighing",
        "title": _('Pesagem'),
        "questions": (
        {
            "id": "gross-weight",
            "title": _('Como sei quanto filamento ainda tem?'),
            "blocks": (
                ("p", _('Coloque o rolo inteiro na balança (fio e carretel juntos) e digite o número no sistema. Ele desconta o peso do carretel vazio sozinho.')),
                ("p", _('Exemplo: a balança marca 1.180 g e o carretel vazio pesa 180 g. Então restam 1.000 g de filamento.')),
            ),
            "related": ("tare",),
        },
        {
            "id": "weigh",
            "title": _('Como peso um rolo?'),
            "blocks": (
                ("p", _('Há três caminhos. Todos pedem um usuário Administrador.')),
                ("ul", (
                    _('Menu “Pesar”: digite o código do rolo (está na etiqueta) e o peso da balança, e toque em “Registrar Peso”.'),
                    _('Na página do rolo: toque em “Pesar”, digite o peso e toque em “Salvar Pesagem”.'),
                    _('Pela câmera do celular, lendo o QR da etiqueta (veja a pergunta seguinte).'),
                )),
            ),
        },
        {
            "id": "qr-scan",
            "title": _('Como leio o QR da etiqueta e peso sem procurar o rolo?'),
            "blocks": (
                ("p", _('QR é o quadradinho cheio de pontos impresso na etiqueta. A câmera lê e abre o rolo certo.')),
                ("ol", (
                    _('Toque no ícone de QR, no alto da tela.'),
                    _('Em “Ao escanear:”, marque “Pesagem”. O aparelho lembra dessa escolha.'),
                    _('Aponte a câmera para o QR.'),
                    _('Digite o número da balança e toque em “Salvar pesagem”.'),
                    _('Toque em “Ler próximo” para o rolo seguinte.'),
                )),
            ),
            "related": ("camera", "qr-use",),
        },
        {
            "id": "tare",
            "title": _('O que é tara? E se eu não souber quanto pesa o carretel vazio?'),
            "blocks": (
                ("p", _('Tara é o peso do carretel vazio. O sistema tira esse peso do número da balança para saber quanto é filamento.')),
                ("p", _('Se não souber, pese um carretel vazio igual. Depois cadastre em “Carretéis vazios” → “+ Novo Modelo” ou, ao cadastrar o rolo, escolha “Não está na lista (digite o peso)” e digite em “Tara Personalizada (g)”.')),
                ("p", _('Sem nenhum peso de carretel, o plástico é contado como filamento, e o sistema mostra um aviso amarelo.')),
            ),
            "related": ("term-tare",),
        },
        {
            "id": "below-tare",
            "title": _('Apareceu “menor que tara”. O que eu faço?'),
            "blocks": (
                ("p", _('O número digitado é menor que o peso do carretel vazio, então a pesagem não foi salva.')),
                ("p", _('Confira se a balança está zerada e em gramas. Se estiver certa, corrija o carretel do rolo em “Editar”. As pesagens já salvas não mudam quando você corrige a tara.')),
            ),
            "related": ("term-tare",),
        },
        {
            "id": "nominal-weight",
            "title": _('Nunca pesei o rolo. Por que ele aparece cheio?'),
            "blocks": (
                ("p", _('Enquanto não há nenhuma pesagem, o sistema usa o “Peso da embalagem (g)”, que é quanto filamento a caixa diz ter, e marca o rolo como “não pesado”.')),
            ),
        },
        ),
    },
    {
        "id": "labels",
        "title": _('Etiquetas'),
        "questions": (
        {
            "id": "labels-pdf",
            "title": _('Como imprimo a etiqueta de um rolo?'),
            "blocks": (
                ("p", _('Na página do rolo, toque em “Etiqueta PDF”. Abre um arquivo que você imprime em qualquer impressora. O tamanho da etiqueta é definido pelo administrador.')),
            ),
        },
        {
            "id": "label-queue",
            "title": _('Como imprimo várias etiquetas de uma vez?'),
            "blocks": (
                ("ol", (
                    _('Junte os rolos na fila: toque em “+ Fila” na página do rolo, ou no ícone de impressora na lista de rolos. O botão “Todos” coloca na fila todos os rolos que aparecem na tela.'),
                    _('No menu, toque em “Fila de Etiquetas” (só aparece quando há algo na fila).'),
                    _('Toque em “Imprimir PDF”. Depois de imprimir, toque em “Limpar Fila”.'),
                )),
            ),
        },
        {
            "id": "labels-niimbot",
            "title": _('Como imprimo direto na impressora Niimbot?'),
            "blocks": (
                ("p", _('Niimbot é uma marca de impressora pequena de etiquetas, que se liga ao aparelho sem fio, por Bluetooth.')),
                ("ol", (
                    _('Ligue a impressora e o Bluetooth do aparelho.'),
                    _('Use o navegador Chrome ou Edge, com o endereço começando por https:// (conexão protegida). Safari e Firefox não imprimem direto. No iPhone, use a etiqueta em PDF.'),
                    _('Toque em “Imprimir Niimbot”, na página do rolo ou na fila, e escolha a impressora na janela que o navegador abrir.'),
                )),
                ("p", _('Impressoras aceitas: {printers}. Se não puder usar a Niimbot, use a etiqueta em PDF.')),
            ),
            "related": ("bluetooth",),
        },
        {
            "id": "qr-use",
            "title": _('Para que serve o quadradinho (QR) da etiqueta?'),
            "blocks": (
                ("p", _('Ele abre a página do rolo quando é lido. Toque no ícone de QR no alto da tela. Se a câmera não funcionar, digite o número do rolo no campo abaixo da imagem e toque em “Buscar”.')),
            ),
            "related": ("qr-address", "camera",),
        },
        ),
    },
    {
        "id": "stock",
        "title": _('Estoque'),
        "questions": (
        {
            "id": "low-stock",
            "title": _('Como vejo o que está acabando?'),
            "blocks": (
                ("p", _('Há duas listas no menu “Relatórios”, e elas respondem perguntas diferentes.')),
                ("ul", (
                    _('“Rolos perto do fim” olha cada rolo sozinho. Um rolo aparece se tiver menos que o limite em gramas OU menos que o limite em porcentagem: basta um dos dois.'),
                    _('“Estoque Baixo” soma todos os rolos ativos do mesmo filamento. Exemplo: com o limite em 1.000 g, dois rolos de 400 g somam 800 g e o filamento aparece.'),
                )),
                ("p", _('Um filamento sem nenhum rolo ativo não aparece nessas listas. Os limites são definidos pelo administrador.')),
            ),
            "related": ("term-limit", "admin-settings",),
        },
        {
            "id": "finish",
            "title": _('O rolo acabou. O que eu faço?'),
            "blocks": (
                ("p", _('Na página do rolo, toque em “Finalizar rolo” e depois em “Sim, finalizar”. O mesmo botão aparece no leitor de QR.')),
                ("p", _('O rolo sai da lista de ativos, o histórico é guardado e ele passa a aparecer em “Ver finalizados”. Não há botão na tela para desfazer.')),
            ),
        },
        {
            "id": "delete",
            "title": _('Finalizar e excluir são a mesma coisa?'),
            "blocks": (
                ("p", _('Não. Finalizar guarda o histórico do rolo. Excluir apaga o rolo e todas as pesagens dele para sempre. Só o administrador exclui, pelo ícone de lixeira na lista de rolos.')),
            ),
        },
        {
            "id": "reports",
            "title": _('Que relatórios existem?'),
            "blocks": (
                ("p", _('Todos ficam no menu “Relatórios”.')),
                ("ul", (
                    _('“Inventário”: tudo o que há em estoque.'),
                    _('“Estatísticas”: contagem de marcas, materiais e cores.'),
                    _('“Por Material” e “Por Local”: quanto há de cada tipo e em cada lugar.'),
                    _('“Histórico de Peso”: as pesagens feitas.'),
                    _('“Histórico de Consumo”: quanto foi gasto em cada mês.'),
                )),
            ),
        },
        ),
    },
    {
        "id": "troubleshooting",
        "title": _('Avisos, senha e problemas'),
        "questions": (
        {
            "id": "notifications",
            "title": _('O sistema pode me avisar no celular?'),
            "blocks": (
                ("ol", (
                    _('Toque no seu nome, no alto da tela, e em “Notificações”.'),
                    _('Toque em “Ativar notificações” e permita quando o aparelho perguntar.'),
                    _('Em “Avisos”, ligue os que quiser e toque em “Salvar”.'),
                )),
                ("p", _('No iPhone (iOS 16.4 ou mais novo), antes disso abra o sistema no Safari, toque em Compartilhar, depois em “Adicionar à Tela de Início”, e abra pelo ícone novo.')),
            ),
        },
        {
            "id": "camera",
            "title": _('A câmera não abre. O que eu faço?'),
            "blocks": (
                ("ul", (
                    _('O endereço precisa começar com https:// (conexão protegida).'),
                    _('Permita o uso da câmera quando o aparelho perguntar. Se você negou, libere nas configurações do navegador.'),
                    _('Para testar, toque no seu nome, “Notificações” e, em “Permissões do celular”, toque em “Testar” ao lado de “Câmera”.'),
                    _('Enquanto isso, digite o número do rolo no leitor e toque em “Buscar”.'),
                )),
            ),
            "related": ("qr-scan",),
        },
        {
            "id": "qr-address",
            "title": _('O QR da etiqueta não abre no meu celular'),
            "blocks": (
                ("p", _('O QR leva para o endereço que o administrador cadastrou em “Configurações”. Se ele estiver errado, ou se o celular não alcançar esse endereço, a página não abre. Peça ao administrador para corrigir e imprima a etiqueta de novo.')),
            ),
            "related": ("qr-use", "admin-settings",),
        },
        {
            "id": "bluetooth",
            "title": _('A impressora Niimbot não conecta'),
            "blocks": (
                ("p", _('Confira se a impressora está ligada e perto, se o Bluetooth está ligado, se o navegador é Chrome ou Edge e se o endereço começa com https://.')),
                ("p", _('A mensagem “Impressora não reconhecida” quer dizer que esse modelo não é aceito. Use a etiqueta em PDF.')),
            ),
            "related": ("labels-niimbot",),
        },
        {
            "id": "password",
            "title": _('Como troco minha senha?'),
            "blocks": (
                ("p", _('Toque no seu nome, no alto da tela, e em “Trocar senha”.')),
            ),
        },
        {
            "id": "two-factor",
            "title": _('O que é a verificação em duas etapas? E se eu perder o celular?'),
            "blocks": (
                ("p", _('É um código extra pedido no login, além da senha (também chamado de 2FA). Ele vem de um aplicativo autenticador no celular (um app gratuito, como o Google Authenticator). Para ligar, toque no seu nome e em “Verificação em duas etapas”.')),
                ("p", _('Ao ligar, guarde os códigos de recuperação. Se perder o celular, digite um deles no lugar do código. Sem nenhum deles, peça ajuda a quem instalou o sistema.')),
            ),
        },
        ),
    },
    {
        "id": "admin",
        "title": _('Para o administrador'),
        "admin": True,
        "questions": (
        {
            "id": "roles",
            "title": _('Outra pessoa pode só olhar, sem mexer?'),
            "blocks": (
                ("ol", (
                    _('No menu “Admin”, toque em “Usuários”.'),
                    _('Em “Novo Usuário”, informe o nome e a senha.'),
                    _('Em “Perfil”, escolha “Somente leitura” e toque em “Criar Usuário”.'),
                )),
                ("p", _('“Somente leitura” consulta e imprime etiquetas. “Administrador” faz tudo. No primeiro acesso, o sistema pede que a pessoa troque a senha.')),
            ),
        },
        {
            "id": "admin-settings",
            "title": _('O que dá para ajustar em Configurações?'),
            "blocks": (
                ("p", _('No menu “Admin” → “Configurações”: o endereço do sistema (usado no QR das etiquetas), a moeda, os limites que avisam estoque baixo, o tamanho da etiqueta e a impressão Niimbot. Ao terminar, toque em “Salvar Configurações”.')),
            ),
        },
        {
            "id": "backup",
            "title": _('Como guardo uma cópia de segurança?'),
            "blocks": (
                ("p", _('Backup é uma cópia de tudo, para o caso de o computador do sistema estragar. No menu “Admin” → “Backup”, toque em “Baixar backup” e guarde o arquivo em outro lugar.')),
                ("p", _('O sistema também faz uma cópia por dia e guarda uma para cada dia da semana (no máximo 7): a nova substitui a do mesmo dia da semana anterior. “Restaurar backup” troca TODOS os dados atuais, inclusive usuários e senhas, pelos do arquivo.')),
            ),
        },
        {
            "id": "update",
            "title": _('Como atualizo o sistema?'),
            "blocks": (
                ("p", _('No menu “Admin” → “Atualizações”. Quando houver versão nova, toque em “Atualizar agora” e espere: o sistema reinicia em 1 ou 2 minutos.')),
            ),
        },
        {
            "id": "integrations",
            "title": _('Como ligo uma balança ou o Home Assistant?'),
            "blocks": (
                ("p", _('No menu “Admin” → “Integrações”. Cada aparelho ou programa usa uma chave de API, que é uma senha longa. O Home Assistant (programa de automação da casa) só consulta. O SpoolmanScale (uma balança que envia o peso sozinha) também altera dados.')),
            ),
        },
        ),
    },
    {
        "id": "glossary",
        "title": _('Palavras difíceis (glossário)'),
        "questions": (
        {
            "id": "term-filament",
            "title": _('Filamento'),
            "blocks": (
                ("p", _('O fio de plástico usado pela impressora 3D. No sistema, é o produto: tipo, marca, linha e cor.')),
            ),
        },
        {
            "id": "term-spool",
            "title": _('Rolo'),
            "blocks": (
                ("p", _('Cada unidade de filamento que você tem, com o seu código (SP-0001).')),
            ),
        },
        {
            "id": "term-empty-spool",
            "title": _('Carretel'),
            "blocks": (
                ("p", _('A roda vazia em que o fio vem enrolado.')),
            ),
        },
        {
            "id": "term-tare",
            "title": _('Tara'),
            "blocks": (
                ("p", _('O peso do carretel vazio. Exemplo: 180 g.')),
            ),
            "related": ("tare",),
        },
        {
            "id": "term-gross-weight",
            "title": _('Peso bruto'),
            "blocks": (
                ("p", _('O número da balança com o rolo inteiro: fio mais carretel.')),
            ),
            "related": ("gross-weight",),
        },
        {
            "id": "term-net-weight",
            "title": _('Filamento (g) ou Peso Atual'),
            "blocks": (
                ("p", _('Quanto de fio resta: peso bruto menos a tara.')),
            ),
        },
        {
            "id": "term-nominal-weight",
            "title": _('Peso da embalagem'),
            "blocks": (
                ("p", _('Quanto filamento a caixa diz ter, sem o carretel. Exemplo: 1.000 g num rolo de 1 kg.')),
            ),
        },
        {
            "id": "term-finished",
            "title": _('Finalizado'),
            "blocks": (
                ("p", _('Rolo que você marcou como acabado. O histórico fica guardado.')),
            ),
            "related": ("finish",),
        },
        {
            "id": "term-label-queue",
            "title": _('Fila de etiquetas'),
            "blocks": (
                ("p", _('A lista de rolos esperando para ter a etiqueta impressa.')),
            ),
            "related": ("label-queue",),
        },
        {
            "id": "term-limit",
            "title": _('Limite'),
            "blocks": (
                ("p", _('O ponto que dispara o aviso de que está acabando.')),
            ),
            "related": ("low-stock",),
        },
        {
            "id": "term-qr-code",
            "title": _('QR code'),
            "blocks": (
                ("p", _('O quadradinho cheio de pontos que a câmera do celular lê.')),
            ),
            "related": ("qr-scan",),
        },
        {
            "id": "term-hex",
            "title": _('Hex'),
            "blocks": (
                ("p", _('Um código que representa uma cor na tela. Exemplo: #000000 é preto.')),
            ),
        },
        {
            "id": "term-url",
            "title": _('URL (endereço)'),
            "blocks": (
                ("p", _('O endereço que se digita no navegador para abrir o sistema.')),
            ),
        },
        {
            "id": "term-https",
            "title": _('HTTPS'),
            "blocks": (
                ("p", _('Conexão protegida: o endereço começa com https://.')),
            ),
        },
        {
            "id": "term-api-key",
            "title": _('Chave de API'),
            "blocks": (
                ("p", _('Uma senha longa para outro aparelho ou programa usar o sistema.')),
            ),
            "related": ("integrations",),
        },
        {
            "id": "term-backup",
            "title": _('Backup'),
            "blocks": (
                ("p", _('Uma cópia de segurança de todos os dados.')),
            ),
            "related": ("backup",),
        },
        {
            "id": "term-2fa",
            "title": _('2FA (verificação em duas etapas)'),
            "blocks": (
                ("p", _('Um código extra pedido no login, além da senha.')),
            ),
            "related": ("two-factor",),
        },
        ),
    },
)

# Glossary terms linked at their first use in an answer: PT key of the text -> (term id,
# the word as it is written in that text in each language).
TERM_LINKS = {
    _('Coloque o rolo inteiro na balança (fio e carretel juntos) e digite o número no sistema. Ele desconta o peso do carretel vazio sozinho.'):
        ("term-empty-spool", {"pt": "carretel vazio", "en": "empty reel", "es": "carrete vacío"}),
    _('O sistema pergunta se quer pôr o rolo na fila de etiquetas. Toque em “Sim, adicionar” se for imprimir a etiqueta.'):
        ("term-label-queue", {"pt": "fila de etiquetas", "en": "label queue", "es": "cola de etiquetas"}),
    _('“Rolos perto do fim” olha cada rolo sozinho. Um rolo aparece se tiver menos que o limite em gramas OU menos que o limite em porcentagem: basta um dos dois.'):
        ("term-limit", {"pt": "limite", "en": "limit", "es": "límite"}),
    _('O endereço precisa começar com https:// (conexão protegida).'):
        ("term-https", {"pt": "https://", "en": "https://", "es": "https://"}),
}


def topic_of(anchor):
    """(topic id, is a question) for a topic or question id; (None, False) if unknown."""
    for topic in TOPICS:
        if anchor == topic["id"]:
            return topic["id"], False
        if any(q["id"] == anchor for q in topic["questions"]):
            return topic["id"], True
    return None, False


def _linked(text, key, lang, term_url, used):
    """Escaped text, with the glossary word turned into a link (once per question)."""
    term, words = TERM_LINKS.get(key, (None, None))
    if term is None or term in used:
        return escape(text)
    word = words[lang if lang in words else "pt"]
    start = text.lower().find(word.lower())
    if start < 0:
        return escape(text)
    used.add(term)
    end = start + len(word)
    return escape(text[:start]) + Markup('<a href="{}">{}</a>').format(
        term_url(term), text[start:end]) + escape(text[end:])


def build(translate, lang, is_admin, printers, term_url):
    """The topics this user may see, translated. Admin topics exist only for admins, so
    no link, search entry or "related" line can reach them otherwise."""
    topics = [t for t in TOPICS if is_admin or not t.get("admin")]
    titles = {q["id"]: translate(q["title"]) for t in topics for q in t["questions"]}

    result = []
    for topic in topics:
        questions = []
        for q in topic["questions"]:
            used, blocks, plain = set(), [], [titles[q["id"]]]

            def render(key):
                text = translate(key)
                if "{printers}" in text:
                    text = text.format(printers=", ".join(printers))
                plain.append(text)
                return _linked(text, key, lang, term_url, used)

            for kind, value in q["blocks"]:
                blocks.append((kind, render(value) if kind == "p" else [render(v) for v in value]))
            questions.append({
                "id": q["id"], "title": titles[q["id"]], "blocks": blocks,
                "text": " ".join(plain),
                "related": [(r, titles[r]) for r in q.get("related", ()) if r in titles],
            })
        result.append({"id": topic["id"], "title": translate(topic["title"]), "questions": questions})
    return result

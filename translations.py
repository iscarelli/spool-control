SUPPORTED = ("pt", "en", "es")

_EN = {
    # ── Nav ──────────────────────────────────────────────────────────────────
    "Filamentos":         "Filaments",
    "Spools":             "Spools",
    "Pesar":              "Weigh",
    "Relatórios":         "Reports",
    "Por Material":       "By Material",
    "Por Local":          "By Location",
    "Estoque Baixo":      "Low Stock",
    "Histórico de Peso":  "Weight History",
    "Fila de Etiquetas":  "Label Queue",
    "Estatísticas":       "Statistics",
    "Inventário":         "Inventory",
    "Admin":              "Admin",
    "Usuários":           "Users",
    "Marcas / Logos":              "Brands / Logos",
    "Nova Marca":                  "New Brand",
    "Nome da Marca":               "Brand Name",
    "Remover marca":               "Remove brand",
    "Remover a marca":             "Remove brand",
    "Buscar logo":                 "Fetch logo",
    "Nenhuma marca cadastrada.":   "No brands registered.",
    "Marca '{brand}' adicionada":              "Brand '{brand}' added",
    "Marca '{brand}' adicionada com logo":     "Brand '{brand}' added with logo",
    "Marca '{brand}' adicionada (logo não encontrado)": "Brand '{brand}' added (logo not found)",
    "Domínio":                                 "Domain",
    "opcional":                                "optional",
    "Se preenchido, busca o logo automaticamente.": "If filled, fetches the logo automatically.",
    "Marca removida":              "Brand removed",
    "Nome da marca é obrigatório": "Brand name is required",
    "Marca possui filamentos vinculados — remova-os antes": "Brand has linked filaments — remove them first",
    "Configurações":      "Settings",
    "Buscar...":          "Search...",
    "Sair":               "Logout",
    "Tema":               "Theme",
    "Login":              "Login",
    "Entrar":             "Sign in",
    "Manter conectado":   "Keep me signed in",

    # ── Updates ──────────────────────────────────────────────────────────────
    "Atualizações":         "Updates",
    "Nova":                 "New",
    "Versão atual":         "Current version",
    "Última versão":        "Latest version",
    "não verificada":       "not checked",
    "Não foi possível verificar a última versão no GitHub. Tente novamente mais tarde.":
        "Could not check the latest version on GitHub. Try again later.",
    "Atualização disponível": "Update available",
    "Ver novidades":        "See what's new",
    "Novidades da v{v}":    "What's new in v{v}",
    "Novidades (v{de} → v{ate})": "What's new (v{de} → v{ate})",
    "Atualizar agora":      "Update now",
    "Sistema atualizado":   "System up to date",
    "Ver novidades desta versão": "See what's new in this version",
    "Atualizado para a v{v} com sucesso": "Successfully updated to v{v}",
    "Atualizando… o serviço será reiniciado, aguarde.":
        "Updating… the service will restart, please wait.",
    "A atualização baixa a última release publicada e reinicia o serviço. Pode levar 1–2 minutos.":
        "The update downloads the latest published release and restarts the service. It may take 1–2 minutes.",
    "Concluído! Recarregando…": "Done! Reloading…",
    "Falha ao iniciar a atualização": "Failed to start the update",
    "Não foi possível carregar o histórico completo; mostrando só as notas da última versão.":
        "Could not load the full history; showing only the latest version's notes.",
    "Ver tudo no GitHub":   "See everything on GitHub",

    # ── Catalog refresh (SpoolmanDB) ────────────────────────────────────────
    "Catálogo de filamentos (SpoolmanDB)": "Filament catalog (SpoolmanDB)",
    "Snapshot atual":       "Current snapshot",
    "no servidor":          "on the server",
    "vendorado no repositório": "vendored in the repository",
    "indisponível":         "unavailable",
    "Última atualização":   "Last update",
    "nunca":                "never",
    "A última tentativa de atualizar o catálogo falhou.":
        "The last attempt to refresh the catalog failed.",
    "O catálogo (marcas, materiais e cores para o botão \"Importar do catálogo\") é atualizado automaticamente todo dia a partir do SpoolmanDB (fonte aberta, MIT). Você também pode forçar uma atualização agora.":
        "The catalog (brands, materials and colors for the \"Import from catalog\" button) refreshes automatically every day from SpoolmanDB (open source, MIT). You can also force a refresh now.",
    "Atualizar catálogo agora": "Refresh catalog now",
    "Erro ao atualizar o catálogo: {e}": "Error refreshing the catalog: {e}",
    "Catálogo atualizado: {n} filamentos, {b} marcas (SpoolmanDB de {fetched})":
        "Catalog updated: {n} filaments, {b} brands (SpoolmanDB from {fetched})",

    # ── Backup / restore ─────────────────────────────────────────────────────
    "Backup":               "Backup",
    "Backup e restauração": "Backup & restore",
    "Fazer backup":         "Create backup",
    "Baixar backup":        "Download backup",
    "Baixar":               "Download",
    "Restaurar backup":     "Restore backup",
    "Baixa um arquivo .zip com o banco de dados (filamentos, spools, usuários, configurações) e os logos das marcas. Guarde-o em local seguro.":
        "Downloads a .zip with the database (filaments, spools, users, settings) and brand logos. Keep it somewhere safe.",
    "A restauração substitui TODOS os dados atuais (incluindo usuários e senhas) pelos do arquivo. Não há como desfazer.":
        "Restoring replaces ALL current data (including users and passwords) with the file's contents. This cannot be undone.",
    "Selecione um arquivo .zip gerado por este sistema.":
        "Select a .zip file generated by this system.",
    "Tem certeza? Todos os dados atuais serão substituídos.":
        "Are you sure? All current data will be replaced.",
    "Após reinstalar o sistema, restaure aqui o último backup para recuperar tudo.":
        "After reinstalling the system, restore your latest backup here to recover everything.",

    # ── Headers / common ─────────────────────────────────────────────────────
    "Material":           "Material",
    "Marca":              "Brand",
    "Marcas":             "Brands",
    "Materiais":          "Materials",
    "Famílias de cor":    "Color families",
    "Família":            "Family",
    "Spools Ativos":      "Active Spools",
    "Total":              "Total",
    "Local":              "Location",
    "Peso":               "Weight",
    "Peso Atual":         "Current Weight",
    "Status":             "Status",
    "Marca / Família":    "Brand / Family",
    "Nome":               "Name",
    "Data/Hora":          "Date/Time",
    "Bruto (g)":          "Gross (g)",
    "Tara (g)":           "Tare (g)",
    "Sem dados":          "No data",
    "ativos":             "active",
    "total":              "total",

    # ── Filaments ────────────────────────────────────────────────────────────
    "Filtrar...":                    "Filter...",
    "+ Novo Filamento":              "+ New Filament",
    "Novo Filamento":                "New Filament",
    "Editar Filamento":              "Edit Filament",
    "Filamento":                     "Filament",
    "Importar do catálogo":          "Import from catalog",
    "Buscar no catálogo de filamentos": "Search the filament catalog",
    "Buscar por marca, material ou cor...": "Search by brand, material or color...",
    "Nenhum filamento encontrado":   "No filament found",
    "Digite para buscar no catálogo.": "Type to search the catalog.",
    "Refine a busca para ver mais.":  "Refine your search to see more.",
    "Fonte: catálogo aberto SpoolmanDB (MIT)": "Source: SpoolmanDB open catalog (MIT)",
    "Fechar":                        "Close",
    "Nenhum filamento cadastrado":   "No filaments registered",
    "Duplicar filamento":            "Duplicate filament",
    "Remover filamento":             "Delete filament",
    "Remover o filamento":           "Delete filament",
    "spool(s) vinculado(s) — remova-os antes de excluir":
        "linked spool(s) — remove them before deleting",
    "ex: Basic, Matte, Rapid, HS":   "e.g.: Basic, Matte, Rapid, HS",
    "Cor (hex)":                     "Color (hex)",
    "Nome da Cor":                   "Color Name",
    "ex: Galaxy Black, Azul Cobalto, Silk Silver": "e.g.: Galaxy Black, Cobalt Blue, Silk Silver",
    "Transparente / translúcido":    "Transparent / translucent",
    "Duas cores":    "Two colors",
    "Segunda cor":    "Second color",
    "Segunda cor (hex)":    "Second color (hex)",
    "Translúcido":                   "Translucent",
    "Diâmetro (mm)":                 "Diameter (mm)",
    "Pesquise ou digite...":         "Search or type...",
    "Remover este filamento?":       "Remove this filament?",
    "Diâmetro":                      "Diameter",
    "Notas":                         "Notes",
    "Carretel Vazio":                "Empty Spool",
    "Ativo":                         "Active",
    "Finalizado":                    "Finished",

    # ── Spools ───────────────────────────────────────────────────────────────
    "todos":                "all",
    "Ver finalizados":      "View finished",
    "Só ativos":            "Active only",
    "Fila: Todos":          "Queue: All",
    "Todos":                "All",
    "+ Novo Spool":         "+ New Spool",
    "Novo Spool":           "New Spool",
    "Editar Spool":         "Edit Spool",
    "Finalizar Spool":      "Finish Spool",
    "Finalizar":            "Finish",
    "Excluir":              "Delete",
    "Marcar spool como finalizado?": "Mark spool as finished?",
    "Excluir este rolo permanentemente? Esta ação não pode ser desfeita.":
        "Delete this spool permanently? This action cannot be undone.",
    "Quantidade":           "Quantity",
    "Deseja adicionar os {n} rolos recém-criados à fila de impressão de etiquetas?":
        "Add the {n} newly created spools to the label print queue?",
    "Nenhum spool encontrado": "No spools found",
    "Nenhum spool cadastrado":   "No spools registered",
    "Filtrar por Spool":    "Filter by Spool",
    "Todos os spools":      "All spools",
    "Spool":                "Spool",
    "Código do Spool":      "Spool Code",
    "Ver todos os spools":  "View all spools",
    "Adicione spools pela página de detalhe ou ao cadastrar um novo.":
        "Add spools from the detail page or when registering a new one.",
    "Use a barra de busca no topo para pesquisar spools e filamentos.":
        "Use the search bar at the top to look up spools and filaments.",
    "Detalhe do Spool":     "Spool detail",
    # Spool form
    "Selecione um filamento...":   "Select a filament...",
    "Editar cor / filamento":      "Edit color / filament",
    "Modelo de Carretel Vazio":    "Empty Spool Model",
    "Tara Personalizada (g)":      "Custom Tare (g)",
    "Preencha com o peso do carretel":  "Enter the spool weight",
    "Local de Armazenamento":      "Storage Location",
    "ex: Gaveta A3, Prateleira 2": "e.g.: Drawer A3, Shelf 2",
    "Data de Compra":              "Purchase Date",
    "Preço":                       "Price",
    "(sem cor)":                   "(no color)",
    "Tara do modelo":              "Model tare",

    # ── Weigh ────────────────────────────────────────────────────────────────
    "Registrar Peso":              "Record Weight",
    "Último peso registrado":      "Last recorded weight",
    "Peso Bruto na Balança (g)":   "Gross Weight on Scale (g)",
    "ex: 1182":                    "e.g.: 1182",
    "de filamento disponível":     "of filament available",
    "Notas (opcional)":            "Notes (optional)",
    "ex: pré-impressão longa":     "e.g.: long pre-print",
    "Salvar Pesagem":              "Save weight",
    "de tara":                     "of tare",
    "Pesagem Rápida":              "Quick Weigh",
    "Aceita SP-0001, SP0001 ou somente o número.": "Accepts SP-0001, SP0001 or just the number.",
    "Peso Bruto (g)":              "Gross Weight (g)",

    # ── Weigh modal ──────────────────────────────────────────────────────────
    "Peso bruto (g)":               "Gross weight (g)",
    "Erro de rede. Tente novamente.": "Network error. Please try again.",
    "% disponível":                 "% available",
    "% de estoque disponível":      "% stock available",
    "Registrar":                    "Register",

    # ── Label queue / printing ───────────────────────────────────────────────
    "Imprimir":             "Print",
    "Imprimir PDF":         "Print PDF",
    "Imprimir Niimbot":     "Print Niimbot",
    "Imprimir Tudo":        "Print All",
    "Limpar Fila":          "Clear Queue",
    "Nenhuma etiqueta na fila.": "No labels in the queue.",
    "Após imprimir, você pode limpar a fila clicando em \"Limpar Fila\".":
        "After printing, you can clear the queue by clicking \"Clear Queue\".",

    # ── Dashboard ────────────────────────────────────────────────────────────
    "Dashboard":          "Dashboard",
    "Restante":           "Remaining",
    "Pesagens Recentes":  "Recent Weighings",
    "Quando":             "When",

    # ── Buttons ──────────────────────────────────────────────────────────────
    "Ver":       "View",
    "Editar":    "Edit",
    "Salvar":    "Save",
    "Cancelar":  "Cancel",
    "Remover":   "Remove",

    # ── Tooltips / misc ──────────────────────────────────────────────────────
    "Adicionar à fila":  "Add to queue",
    "Remover da fila":   "Remove from queue",
    "Sem local":         "No location set",

    # ── Reports ──────────────────────────────────────────────────────────────
    "Relatório por Material":  "Report by Material",
    "Relatório por Local":     "Report by Location",
    "Histórico":               "History",
    "Histórico de Pesagens":   "Weighing History",
    "Filtrar por Filamento":   "Filter by Filament",
    "Todos os filamentos":     "All filaments",
    "Filtrar":                 "Filter",
    "Limpar":                  "Clear",
    "Nenhuma pesagem registrada": "No weighings recorded",
    "Estoque por Material":    "Stock by Material",
    "Estoque por Local":       "Stock by Location",
    "Distribuição":            "Distribution",
    "Critério: peso atual":    "Criteria: current weight",
    "OU":                      "OR",
    "Busca":                   "Search",
    "Resultados para":         "Results for",
    "Nenhum resultado encontrado para": "No results found for",

    # ── Admin: users ─────────────────────────────────────────────────────────
    "Gerenciamento de Usuários": "User Management",
    "Novo Usuário":              "New User",
    "Usuário":                   "User",
    "Senha":                     "Password",
    "Perfil":                    "Role",
    "Viewer (somente leitura)":  "Viewer (read only)",
    "Criar Usuário":             "Create User",
    "Usuários Cadastrados":      "Registered Users",
    "Criado em":                 "Created on",
    "você":                      "you",
    "Alterar senha de":          "Change password for",
    "Nova senha":                "New password",

    # ── Admin: brands ────────────────────────────────────────────────────────
    "Informe o domínio da marca para buscar o logo automaticamente via":
        "Enter the brand domain to fetch the logo automatically via",
    "e salvar localmente. Ou faça upload manual de um arquivo PNG/JPG/SVG.":
        "and save it locally. Or upload a PNG/JPG/SVG file manually.",
    "filamento(s)":              "filament(s)",
    "ex: bambulab.com":          "e.g.: bambulab.com",
    "Upload":                    "Upload",
    "Nenhuma marca cadastrada. Adicione filamentos primeiro.":
        "No brands registered. Add filaments first.",

    # ── Admin: settings ──────────────────────────────────────────────────────
    "Configurações do Sistema":  "System Settings",
    "Geral":                     "General",
    "Moeda":                     "Currency",
    "Símbolo e formato usados nos preços. Independente do idioma da interface.":
        "Symbol and format used for prices. Independent of the interface language.",
    "URL Base do Sistema":       "System Base URL",
    "Etiquetas":                 "Labels",
    "Largura":                   "Width",
    "Altura":                    "Height",
    "Tamanho do PDF gerado para impressão térmica. Padrão:":
        "Size of the PDF generated for thermal printing. Default:",
    "Fontes e QR code escalam automaticamente.": "Fonts and QR code scale automatically.",
    "Impressão Direta (Niimbot)": "Direct Printing (Niimbot)",
    "Modelo da impressora":      "Printer model",
    "Tamanho da etiqueta":       "Label size",
    "Usado pelo botão":          "Used by the button",
    "(Web Bluetooth, direto do navegador). Requer Chrome/Edge em HTTPS. Não afeta o PDF acima.":
        "(Web Bluetooth, straight from the browser). Requires Chrome/Edge over HTTPS. Does not affect the PDF above.",
    # Niimbot — mensagens client-side (driver vendorado é só em inglês; tradução aqui)
    "identificando impressora…":  "identifying printer…",
    "imprimindo…":                "printing…",
    "Impresso":                   "Printed",
    "Nenhuma impressora selecionada.": "No printer selected.",
    "Falha na impressão.":        "Print failed.",
    "Use Chrome ou Edge em HTTPS para imprimir direto na Niimbot.":
        "Use Chrome or Edge over HTTPS to print straight to the Niimbot.",
    "Impressora não reconhecida ({printer}). Atualize o app ou reporte.":
        "Unrecognized printer ({printer}). Update the app or report it.",
    "Salvar Configurações":      "Save Settings",

    # ── Error page ───────────────────────────────────────────────────────────
    "Erro":                      "Error",
    "Voltar ao início":          "Back to home",
    "Acesso negado":             "Access denied",
    "Página não encontrada":     "Page not found",
    "Método não permitido":      "Method not allowed",
    "Requisição inválida":              "Invalid request",
    "Erro interno do servidor":         "Internal server error",
    "Erro ao processar. Tente novamente.": "Processing error. Please try again.",

    # ── Spool models ─────────────────────────────────────────────────────────
    "+ Novo Modelo":             "+ New Model",
    "Cadastre os modelos de carretel vazio para que o sistema possa calcular o peso real de filamento disponível.":
        "Register empty spool models so the system can calculate the real available filament weight.",
    "Tara (g)":                  "Tare (g)",
    "Nenhum modelo cadastrado":  "No models registered",
    "Editar Modelo":             "Edit Model",
    "Novo Modelo":               "New Model",
    "Novo Modelo de Carretel":   "New empty spool model",
    "ex: Bambu Lab Standard 1kg": "e.g.: Bambu Lab Standard 1kg",
    "Peso do Carretel Vazio (g)": "Empty Spool Weight (g)",
    "ex: 250":                   "e.g.: 250",

    # ── Flash / mensagens do servidor ────────────────────────────────────────
    "Sessão expirada ou token inválido. Tente novamente.": "Session expired or invalid token. Please try again.",
    "Muitas tentativas. Aguarde {min} minutos e tente novamente.": "Too many attempts. Wait {min} minutes and try again.",
    "Usuário ou senha incorretos": "Incorrect username or password",
    "Filamento cadastrado com sucesso": "Filament added",
    "Cor":                  "Color",
    "Cadastrar rolo":       "Add spool",
    "Deseja cadastrar um rolo deste filamento agora?": "Add a spool of this filament now?",
    "Sim, cadastrar rolo":  "Yes, add a spool",
    "Filamento atualizado": "Filament updated",
    "Filamento duplicado — editando cópia": "Filament duplicated — editing copy",
    "Filamento removido": "Filament removed",
    "Filamento possui spools associados": "Filament has associated spools",
    "Modelo de carretel cadastrado": "Spool model registered",
    "Modelo atualizado": "Model updated",
    "Modelo removido": "Model removed",
    "Modelo em uso por spools existentes": "Model in use by existing spools",
    "Rolo cadastrado com sucesso": "Spool added",
    "{n} rolos cadastrados (SP-{first} a SP-{last})": "{n} spools registered (SP-{first} to SP-{last})",
    "Rolo SP-{code} excluído": "Spool SP-{code} deleted",
    "Rolo atualizado": "Spool updated",
    "Rolo marcado como finalizado": "Spool marked as finished",
    "Expanda o grupo e pese o rolo pelo SP da etiqueta": "Expand the group and weigh the spool by its label SP",
    "Expanda o grupo para editar um rolo": "Expand the group to edit a spool",
    "Expanda o grupo para excluir um rolo": "Expand the group to delete a spool",
    "Finalizar {n} rolos?": "Finish {n} spools?",
    "{n} rolos finalizados": "{n} spools finished",
    "Abre a página do filamento, com todos os rolos dele": "Opens the filament page, with all its spools",
    "Adiciona os {n} rolos do grupo à fila de etiquetas": "Adds the {n} spools in this group to the label queue",
    "Remove os {n} rolos do grupo da fila de etiquetas": "Removes the {n} spools in this group from the label queue",
    "Cadastra mais rolos iguais a estes (quantidade começa em 1)": "Adds more spools like these (quantity starts at 1)",
    "Finaliza os {n} rolos do grupo (pede confirmação)": "Finishes the {n} spools in this group (asks for confirmation)",
    "Peso bruto ({g:.0f}g) menor que tara ({t:.0f}g). Verifique.": "Gross weight ({g:.0f}g) lower than tare ({t:.0f}g). Please check.",
    "Peso registrado: {n:.0f}g de filamento": "Weight recorded: {n:.0f}g of filament",
    "Valor inválido": "Invalid value",
    "Código de rolo inválido": "Invalid spool code",
    "Rolo SP-{code} não encontrado": "Spool SP-{code} not found",
    "Peso bruto inválido": "Invalid gross weight",
    "SP-{code} — {n:.0f}g de filamento (bruto {g:.0f}g − tara {t:.0f}g)": "SP-{code} — {n:.0f}g of filament (gross {g:.0f}g − tare {t:.0f}g)",
    "Adicionado à fila de impressão": "Added to the print queue",
    "{n} rolo(s) adicionado(s) à fila de impressão": "{n} spool(s) added to the print queue",
    "Fila vazia": "Queue empty",
    "{n} rolo(s) removido(s) da fila": "{n} spool(s) removed from the queue",
    "Fila limpa": "Queue cleared",
    "Usuário e senha são obrigatórios": "Username and password are required",
    "Usuário já existe": "User already exists",
    "Usuário {u} criado": "User {u} created",
    "Senha não pode ser vazia": "Password cannot be empty",
    "A senha precisa ter pelo menos {n} caracteres": "Password must be at least {n} characters long",
    "Senha atualizada": "Password updated",
    "Você não pode deletar seu próprio usuário": "You cannot delete your own user",
    "Usuário removido": "User removed",
    "Marca e domínio são obrigatórios": "Brand and domain are required",
    "Logo de '{brand}' baixado com sucesso": "Logo for '{brand}' downloaded successfully",
    "Não foi possível baixar o logo via Clearbit para '{domain}'": "Could not download the logo via Clearbit for '{domain}'",
    "Selecione um arquivo": "Select a file",
    "Arquivo inválido": "Invalid file",
    "Formato não suportado (PNG, JPG ou WEBP)": "Unsupported format (PNG, JPG or WEBP)",
    "Logo de '{brand}' salvo": "Logo for '{brand}' saved",
    "Configurações salvas": "Settings saved",
    "Selecione um arquivo de backup (.zip)": "Select a backup file (.zip)",
    "Arquivo inválido — não é um .zip de backup": "Invalid file — not a backup .zip",
    "Backup inválido: spool.db ausente no arquivo": "Invalid backup: spool.db missing in the file",
    "Backup inválido: o banco não tem a estrutura do Spool Control": "Invalid backup: the database doesn't have the Spool Control structure",
    "Backup restaurado com sucesso ({n} logo(s)). Recomendado sair e entrar novamente.": "Backup restored successfully ({n} logo(s)). It's recommended to log out and back in.",

    # ── 2FA (verificação em duas etapas) ─────────────────────────────────────
    "Verificação em duas etapas":     "Two-factor authentication",
    "Verificar":                      "Verify",
    "Cancelar":                       "Cancel",
    "Código de verificação":          "Verification code",
    "Código inválido":                "Invalid code",
    "Digite o código de 6 dígitos do seu app autenticador, ou um código de recuperação.":
        "Enter the 6-digit code from your authenticator app, or a recovery code.",
    "Verificação em duas etapas ativada":   "Two-factor authentication enabled",
    "Verificação em duas etapas desativada": "Two-factor authentication disabled",
    "Novos códigos de recuperação gerados": "New recovery codes generated",
    "Sessão expirada. Tente novamente.":    "Session expired. Please try again.",
    "Códigos de recuperação":               "Recovery codes",
    "Guarde estes códigos em local seguro. Cada um serve UMA vez se você perder o acesso ao app autenticador. Eles NÃO serão mostrados novamente.":
        "Store these codes somewhere safe. Each works ONCE if you lose access to your authenticator app. They will NOT be shown again.",
    "A verificação em duas etapas está ativa nesta conta.":
        "Two-factor authentication is active on this account.",
    "Códigos de recuperação restantes:":    "Recovery codes remaining:",
    "Regenerar códigos de recuperação":     "Regenerate recovery codes",
    "Gera 8 códigos novos e invalida os antigos. Use se acabaram ou se você os perdeu.":
        "Generates 8 new codes and invalidates the old ones. Use if you ran out or lost them.",
    "Regenerar":                            "Regenerate",
    "Desativar 2FA":                        "Disable 2FA",
    "Adicione uma camada extra de segurança ao login: além da senha, será pedido um código gerado por um app autenticador (Google Authenticator, Authy, FreeOTP…).":
        "Add an extra layer of login security: besides your password, you'll be asked for a code from an authenticator app (Google Authenticator, Authy, FreeOTP…).",
    "Ativar verificação em duas etapas":    "Enable two-factor authentication",
    "Escaneie o QR Code abaixo com o seu app autenticador.":
        "Scan the QR code below with your authenticator app.",
    "Digite o código de 6 dígitos exibido pelo app para confirmar.":
        "Enter the 6-digit code shown by the app to confirm.",
    "Não consegue escanear? Use esta chave:": "Can't scan? Use this key:",
    "Ativar":                               "Enable",
    "Copiar códigos":                       "Copy codes",
    "Copiado!":                             "Copied!",
    "Proteja sua conta com verificação em duas etapas":
        "Protect your account with two-factor authentication",
    "Você pode ativar agora ou depois, na sua conta.":
        "You can enable it now or later, from your account.",
    "Agora não":                            "Not now",
    "Ativar agora":                         "Enable now",

    # ── Color buckets (stats) ────────────────────────────────────────────────
    "Preto":    "Black",
    "Branco":   "White",
    "Cinza":    "Gray",
    "Vermelho": "Red",
    "Laranja":  "Orange",
    "Amarelo":  "Yellow",
    "Verde":    "Green",
    "Ciano":    "Cyan",
    "Azul":     "Blue",
    "Roxo":     "Purple",
    "Rosa":     "Pink",
    "Marrom":   "Brown",
    # ── Passkeys (2FA) ──
    "Passkeys (Face ID / Touch ID)": "Passkeys (Face ID / Touch ID)",
    "Confirme o login com Face ID, Touch ID ou o desbloqueio do aparelho em vez de digitar o código. O código do app autenticador continua funcionando.": "Confirm sign-in with Face ID, Touch ID or your device unlock instead of typing the code. The authenticator app code still works.",
    "Criada em": "Created",
    "Último uso": "Last used",
    "Remover esta passkey?": "Remove this passkey?",
    "Nome (opcional)": "Name (optional)",
    "Adicionar passkey": "Add passkey",
    "Cadastro cancelado.": "Registration cancelled.",
    "Esta passkey já está registrada.": "This passkey is already registered.",
    "Este navegador não suporta passkeys (é preciso HTTPS).": "This browser does not support passkeys (HTTPS is required).",
    "Não foi possível registrar a passkey.": "Could not register the passkey.",
    "Isto também remove todas as suas passkeys.": "This also removes all your passkeys.",
    "Verificação cancelada.": "Verification cancelled.",
    "Não foi possível usar a passkey. Use o código abaixo.": "Could not use the passkey. Use the code below.",
    "Entrar com Face ID / passkey": "Sign in with Face ID / passkey",
    "ou": "or",
    "Passkey": "Passkey",
    "Não autorizado": "Unauthorized",
    "Ative a verificação em duas etapas antes de adicionar uma passkey.": "Turn on two-step verification before adding a passkey.",
    "Passkey não encontrada.": "Passkey not found.",
    "Nenhuma passkey registrada.": "No passkey registered.",
    "Passkey inválida": "Invalid passkey",
}

_ES = {
    # ── Nav ──────────────────────────────────────────────────────────────────
    "Filamentos":         "Filamentos",
    "Spools":             "Bobinas",
    "Pesar":              "Pesar",
    "Relatórios":         "Informes",
    "Por Material":       "Por Material",
    "Por Local":          "Por Ubicación",
    "Estoque Baixo":      "Stock Bajo",
    "Histórico de Peso":  "Historial de Peso",
    "Fila de Etiquetas":  "Cola de Etiquetas",
    "Estatísticas":       "Estadísticas",
    "Inventário":         "Inventario",
    "Admin":              "Admin",
    "Usuários":           "Usuarios",
    "Marcas / Logos":              "Marcas / Logos",
    "Nova Marca":                  "Nueva Marca",
    "Nome da Marca":               "Nombre de Marca",
    "Remover marca":               "Eliminar marca",
    "Remover a marca":             "Eliminar la marca",
    "Buscar logo":                 "Buscar logo",
    "Nenhuma marca cadastrada.":   "Ninguna marca registrada.",
    "Marca '{brand}' adicionada":              "Marca '{brand}' agregada",
    "Marca '{brand}' adicionada com logo":     "Marca '{brand}' agregada con logo",
    "Marca '{brand}' adicionada (logo não encontrado)": "Marca '{brand}' agregada (logo no encontrado)",
    "Domínio":                                 "Dominio",
    "opcional":                                "opcional",
    "Se preenchido, busca o logo automaticamente.": "Si se completa, busca el logo automáticamente.",
    "Marca removida":              "Marca eliminada",
    "Nome da marca é obrigatório": "El nombre de la marca es obligatorio",
    "Marca possui filamentos vinculados — remova-os antes": "La marca tiene filamentos vinculados — elimínalos primero",
    "Configurações":      "Ajustes",
    "Buscar...":          "Buscar...",
    "Sair":               "Salir",
    "Tema":               "Tema",
    "Login":              "Iniciar sesión",
    "Entrar":             "Entrar",
    "Manter conectado":   "Mantener la sesión iniciada",

    # ── Updates ──────────────────────────────────────────────────────────────
    "Atualizações":         "Actualizaciones",
    "Nova":                 "Nueva",
    "Versão atual":         "Versión actual",
    "Última versão":        "Última versión",
    "não verificada":       "no verificada",
    "Não foi possível verificar a última versão no GitHub. Tente novamente mais tarde.":
        "No se pudo verificar la última versión en GitHub. Inténtalo de nuevo más tarde.",
    "Atualização disponível": "Actualización disponible",
    "Ver novidades":        "Ver novedades",
    "Novidades da v{v}":    "Novedades de la v{v}",
    "Novidades (v{de} → v{ate})": "Novedades (v{de} → v{ate})",
    "Atualizar agora":      "Actualizar ahora",
    "Sistema atualizado":   "Sistema actualizado",
    "Ver novidades desta versão": "Ver novedades de esta versión",
    "Atualizado para a v{v} com sucesso": "Actualizado a la v{v} con éxito",
    "Atualizando… o serviço será reiniciado, aguarde.":
        "Actualizando… el servicio se reiniciará, espera.",
    "A atualização baixa a última release publicada e reinicia o serviço. Pode levar 1–2 minutos.":
        "La actualización descarga la última versión publicada y reinicia el servicio. Puede tardar 1–2 minutos.",
    "Concluído! Recarregando…": "¡Listo! Recargando…",
    "Falha ao iniciar a atualização": "Error al iniciar la actualización",
    "Não foi possível carregar o histórico completo; mostrando só as notas da última versão.":
        "No se pudo cargar el historial completo; mostrando solo las notas de la última versión.",
    "Ver tudo no GitHub":   "Ver todo en GitHub",

    # ── Catalog refresh (SpoolmanDB) ────────────────────────────────────────
    "Catálogo de filamentos (SpoolmanDB)": "Catálogo de filamentos (SpoolmanDB)",
    "Snapshot atual":       "Snapshot actual",
    "no servidor":          "en el servidor",
    "vendorado no repositório": "vendorado en el repositorio",
    "indisponível":         "no disponible",
    "Última atualização":   "Última actualización",
    "nunca":                "nunca",
    "A última tentativa de atualizar o catálogo falhou.":
        "El último intento de actualizar el catálogo falló.",
    "O catálogo (marcas, materiais e cores para o botão \"Importar do catálogo\") é atualizado automaticamente todo dia a partir do SpoolmanDB (fonte aberta, MIT). Você também pode forçar uma atualização agora.":
        "El catálogo (marcas, materiales y colores para el botón \"Importar del catálogo\") se actualiza automáticamente cada día desde SpoolmanDB (fuente abierta, MIT). También puedes forzar una actualización ahora.",
    "Atualizar catálogo agora": "Actualizar catálogo ahora",
    "Erro ao atualizar o catálogo: {e}": "Error al actualizar el catálogo: {e}",
    "Catálogo atualizado: {n} filamentos, {b} marcas (SpoolmanDB de {fetched})":
        "Catálogo actualizado: {n} filamentos, {b} marcas (SpoolmanDB de {fetched})",

    # ── Backup / restore ─────────────────────────────────────────────────────
    "Backup":               "Copia de seguridad",
    "Backup e restauração": "Copia y restauración",
    "Fazer backup":         "Crear copia",
    "Baixar backup":        "Descargar copia",
    "Baixar":               "Descargar",
    "Restaurar backup":     "Restaurar copia",
    "Baixa um arquivo .zip com o banco de dados (filamentos, spools, usuários, configurações) e os logos das marcas. Guarde-o em local seguro.":
        "Descarga un .zip con la base de datos (filamentos, bobinas, usuarios, ajustes) y los logos de marcas. Guárdalo en un lugar seguro.",
    "A restauração substitui TODOS os dados atuais (incluindo usuários e senhas) pelos do arquivo. Não há como desfazer.":
        "La restauración reemplaza TODOS los datos actuales (incluidos usuarios y contraseñas) por los del archivo. No se puede deshacer.",
    "Selecione um arquivo .zip gerado por este sistema.":
        "Selecciona un archivo .zip generado por este sistema.",
    "Tem certeza? Todos os dados atuais serão substituídos.":
        "¿Seguro? Todos los datos actuales serán reemplazados.",
    "Após reinstalar o sistema, restaure aqui o último backup para recuperar tudo.":
        "Tras reinstalar el sistema, restaura aquí la última copia para recuperar todo.",

    # ── Headers / common ─────────────────────────────────────────────────────
    "Material":           "Material",
    "Marca":              "Marca",
    "Marcas":             "Marcas",
    "Materiais":          "Materiales",
    "Famílias de cor":    "Familias de color",
    "Família":            "Familia",
    "Spools Ativos":      "Bobinas Activas",
    "Total":              "Total",
    "Local":              "Ubicación",
    "Peso":               "Peso",
    "Peso Atual":         "Peso Actual",
    "Status":             "Estado",
    "Marca / Família":    "Marca / Familia",
    "Nome":               "Nombre",
    "Data/Hora":          "Fecha/Hora",
    "Bruto (g)":          "Bruto (g)",
    "Tara (g)":           "Tara (g)",
    "Sem dados":          "Sin datos",
    "ativos":             "activas",
    "total":              "total",

    # ── Filaments ────────────────────────────────────────────────────────────
    "Filtrar...":                    "Filtrar...",
    "+ Novo Filamento":              "+ Nuevo Filamento",
    "Novo Filamento":                "Nuevo Filamento",
    "Editar Filamento":              "Editar Filamento",
    "Filamento":                     "Filamento",
    "Importar do catálogo":          "Importar del catálogo",
    "Buscar no catálogo de filamentos": "Buscar en el catálogo de filamentos",
    "Buscar por marca, material ou cor...": "Buscar por marca, material o color...",
    "Nenhum filamento encontrado":   "Ningún filamento encontrado",
    "Digite para buscar no catálogo.": "Escribe para buscar en el catálogo.",
    "Refine a busca para ver mais.":  "Refina la búsqueda para ver más.",
    "Fonte: catálogo aberto SpoolmanDB (MIT)": "Fuente: catálogo abierto SpoolmanDB (MIT)",
    "Fechar":                        "Cerrar",
    "Nenhum filamento cadastrado":   "Ningún filamento registrado",
    "Duplicar filamento":            "Duplicar filamento",
    "Remover filamento":             "Eliminar filamento",
    "Remover o filamento":           "Eliminar el filamento",
    "spool(s) vinculado(s) — remova-os antes de excluir":
        "bobina(s) vinculada(s) — elimínalas antes de borrar",
    "ex: Basic, Matte, Rapid, HS":   "ej.: Basic, Matte, Rapid, HS",
    "Cor (hex)":                     "Color (hex)",
    "Nome da Cor":                   "Nombre del Color",
    "ex: Galaxy Black, Azul Cobalto, Silk Silver": "ej.: Galaxy Black, Azul Cobalto, Silk Silver",
    "Transparente / translúcido":    "Transparente / translúcido",
    "Duas cores":    "Dos colores",
    "Segunda cor":    "Segundo color",
    "Segunda cor (hex)":    "Segundo color (hex)",
    "Translúcido":                   "Translúcido",
    "Diâmetro (mm)":                 "Diámetro (mm)",
    "Pesquise ou digite...":         "Busca o escribe...",
    "Remover este filamento?":       "¿Eliminar este filamento?",
    "Diâmetro":                      "Diámetro",
    "Notas":                         "Notas",
    "Carretel Vazio":                "Carrete Vacío",
    "Ativo":                         "Activo",
    "Finalizado":                    "Finalizado",

    # ── Spools ───────────────────────────────────────────────────────────────
    "todos":                "todas",
    "Ver finalizados":      "Ver finalizadas",
    "Só ativos":            "Solo activas",
    "Fila: Todos":          "Cola: Todas",
    "Todos":                "Todas",
    "+ Novo Spool":         "+ Nueva Bobina",
    "Novo Spool":           "Nueva Bobina",
    "Editar Spool":         "Editar Bobina",
    "Finalizar Spool":      "Finalizar Bobina",
    "Finalizar":            "Finalizar",
    "Excluir":              "Eliminar",
    "Marcar spool como finalizado?": "¿Marcar la bobina como finalizada?",
    "Excluir este rolo permanentemente? Esta ação não pode ser desfeita.":
        "¿Eliminar esta bobina permanentemente? Esta acción no se puede deshacer.",
    "Quantidade":           "Cantidad",
    "Deseja adicionar os {n} rolos recém-criados à fila de impressão de etiquetas?":
        "¿Agregar las {n} bobinas recién creadas a la cola de impresión de etiquetas?",
    "Nenhum spool encontrado": "Ninguna bobina encontrada",
    "Nenhum spool cadastrado":   "Ninguna bobina registrada",
    "Filtrar por Spool":    "Filtrar por Bobina",
    "Todos os spools":      "Todas las bobinas",
    "Spool":                "Bobina",
    "Código do Spool":      "Código de la Bobina",
    "Ver todos os spools":  "Ver todas las bobinas",
    "Adicione spools pela página de detalhe ou ao cadastrar um novo.":
        "Agrega bobinas desde la página de detalle o al registrar una nueva.",
    "Use a barra de busca no topo para pesquisar spools e filamentos.":
        "Usa la barra de búsqueda de arriba para buscar bobinas y filamentos.",
    "Detalhe do Spool":     "Detalle de la bobina",
    # Spool form
    "Selecione um filamento...":   "Selecciona un filamento...",
    "Editar cor / filamento":      "Editar color / filamento",
    "Modelo de Carretel Vazio":    "Modelo de Carrete Vacío",
    "Tara Personalizada (g)":      "Tara Personalizada (g)",
    "Preencha com o peso do carretel":  "Ingresa el peso del carrete",
    "Local de Armazenamento":      "Lugar de Almacenamiento",
    "ex: Gaveta A3, Prateleira 2": "ej.: Cajón A3, Estante 2",
    "Data de Compra":              "Fecha de Compra",
    "Preço":                       "Precio",
    "(sem cor)":                   "(sin color)",
    "Tara do modelo":              "Tara del modelo",

    # ── Weigh ────────────────────────────────────────────────────────────────
    "Registrar Peso":              "Registrar Peso",
    "Último peso registrado":      "Último peso registrado",
    "Peso Bruto na Balança (g)":   "Peso Bruto en la Balanza (g)",
    "ex: 1182":                    "ej.: 1182",
    "de filamento disponível":     "de filamento disponible",
    "Notas (opcional)":            "Notas (opcional)",
    "ex: pré-impressão longa":     "ej.: preimpresión larga",
    "Salvar Pesagem":              "Guardar Pesaje",
    "de tara":                     "de tara",
    "Pesagem Rápida":              "Pesaje Rápido",
    "Aceita SP-0001, SP0001 ou somente o número.": "Acepta SP-0001, SP0001 o solo el número.",
    "Peso Bruto (g)":              "Peso Bruto (g)",

    # ── Weigh modal ──────────────────────────────────────────────────────────
    "Peso bruto (g)":               "Peso bruto (g)",
    "Erro de rede. Tente novamente.": "Error de red. Inténtalo de nuevo.",
    "% disponível":                 "% disponible",
    "% de estoque disponível":      "% de stock disponible",
    "Registrar":                    "Registrar",

    # ── Label queue / printing ───────────────────────────────────────────────
    "Imprimir":             "Imprimir",
    "Imprimir PDF":         "Imprimir PDF",
    "Imprimir Niimbot":     "Imprimir Niimbot",
    "Imprimir Tudo":        "Imprimir Todo",
    "Limpar Fila":          "Vaciar Cola",
    "Nenhuma etiqueta na fila.": "No hay etiquetas en la cola.",
    "Após imprimir, você pode limpar a fila clicando em \"Limpar Fila\".":
        "Después de imprimir, puedes vaciar la cola con \"Vaciar Cola\".",

    # ── Dashboard ────────────────────────────────────────────────────────────
    "Dashboard":          "Panel",
    "Restante":           "Restante",
    "Pesagens Recentes":  "Pesajes Recientes",
    "Quando":             "Cuándo",

    # ── Buttons ──────────────────────────────────────────────────────────────
    "Ver":       "Ver",
    "Editar":    "Editar",
    "Salvar":    "Guardar",
    "Cancelar":  "Cancelar",
    "Remover":   "Eliminar",

    # ── Tooltips / misc ──────────────────────────────────────────────────────
    "Adicionar à fila":  "Agregar a la cola",
    "Remover da fila":   "Quitar de la cola",
    "Sem local":         "Sin ubicación",

    # ── Reports ──────────────────────────────────────────────────────────────
    "Relatório por Material":  "Informe por Material",
    "Relatório por Local":     "Informe por Ubicación",
    "Histórico":               "Historial",
    "Histórico de Pesagens":   "Historial de Pesajes",
    "Filtrar por Filamento":   "Filtrar por Filamento",
    "Todos os filamentos":     "Todos los filamentos",
    "Filtrar":                 "Filtrar",
    "Limpar":                  "Limpiar",
    "Nenhuma pesagem registrada": "Ningún pesaje registrado",
    "Estoque por Material":    "Stock por Material",
    "Estoque por Local":       "Stock por Ubicación",
    "Distribuição":            "Distribución",
    "Critério: peso atual":    "Criterio: peso actual",
    "OU":                      "O",
    "Busca":                   "Búsqueda",
    "Resultados para":         "Resultados para",
    "Nenhum resultado encontrado para": "Ningún resultado encontrado para",

    # ── Admin: users ─────────────────────────────────────────────────────────
    "Gerenciamento de Usuários": "Gestión de Usuarios",
    "Novo Usuário":              "Nuevo Usuario",
    "Usuário":                   "Usuario",
    "Senha":                     "Contraseña",
    "Perfil":                    "Perfil",
    "Viewer (somente leitura)":  "Viewer (solo lectura)",
    "Criar Usuário":             "Crear Usuario",
    "Usuários Cadastrados":      "Usuarios Registrados",
    "Criado em":                 "Creado el",
    "você":                      "tú",
    "Alterar senha de":          "Cambiar contraseña de",
    "Nova senha":                "Nueva contraseña",

    # ── Admin: brands ────────────────────────────────────────────────────────
    "Informe o domínio da marca para buscar o logo automaticamente via":
        "Indica el dominio de la marca para buscar el logo automáticamente vía",
    "e salvar localmente. Ou faça upload manual de um arquivo PNG/JPG/SVG.":
        "y guardarlo localmente. O sube un archivo PNG/JPG/SVG manualmente.",
    "filamento(s)":              "filamento(s)",
    "ex: bambulab.com":          "ej.: bambulab.com",
    "Upload":                    "Subir",
    "Nenhuma marca cadastrada. Adicione filamentos primeiro.":
        "Ninguna marca registrada. Agrega filamentos primero.",

    # ── Admin: settings ──────────────────────────────────────────────────────
    "Configurações do Sistema":  "Ajustes del Sistema",
    "Geral":                     "General",
    "Moeda":                     "Moneda",
    "Símbolo e formato usados nos preços. Independente do idioma da interface.":
        "Símbolo y formato usados en los precios. Independiente del idioma de la interfaz.",
    "URL Base do Sistema":       "URL Base del Sistema",
    "Etiquetas":                 "Etiquetas",
    "Largura":                   "Ancho",
    "Altura":                    "Alto",
    "Tamanho do PDF gerado para impressão térmica. Padrão:":
        "Tamaño del PDF generado para impresión térmica. Predeterminado:",
    "Fontes e QR code escalam automaticamente.": "Las fuentes y el QR escalan automáticamente.",
    "Impressão Direta (Niimbot)": "Impresión Directa (Niimbot)",
    "Modelo da impressora":      "Modelo de impresora",
    "Tamanho da etiqueta":       "Tamaño de la etiqueta",
    "Usado pelo botão":          "Usado por el botón",
    "(Web Bluetooth, direto do navegador). Requer Chrome/Edge em HTTPS. Não afeta o PDF acima.":
        "(Web Bluetooth, directo desde el navegador). Requiere Chrome/Edge en HTTPS. No afecta al PDF de arriba.",
    # Niimbot — mensajes del cliente (el driver vendorizado es solo en inglés)
    "identificando impressora…":  "identificando impresora…",
    "imprimindo…":                "imprimiendo…",
    "Impresso":                   "Impreso",
    "Nenhuma impressora selecionada.": "Ninguna impresora seleccionada.",
    "Falha na impressão.":        "Error al imprimir.",
    "Use Chrome ou Edge em HTTPS para imprimir direto na Niimbot.":
        "Usa Chrome o Edge en HTTPS para imprimir directo en la Niimbot.",
    "Impressora não reconhecida ({printer}). Atualize o app ou reporte.":
        "Impresora no reconocida ({printer}). Actualiza la app o repórtalo.",
    "Salvar Configurações":      "Guardar Ajustes",

    # ── Error page ───────────────────────────────────────────────────────────
    "Erro":                      "Error",
    "Voltar ao início":          "Volver al inicio",
    "Acesso negado":             "Acceso denegado",
    "Página não encontrada":     "Página no encontrada",
    "Método não permitido":      "Método no permitido",
    "Requisição inválida":              "Solicitud inválida",
    "Erro interno do servidor":         "Error interno del servidor",
    "Erro ao processar. Tente novamente.": "Error al procesar. Inténtalo de nuevo.",

    # ── Spool models ─────────────────────────────────────────────────────────
    "+ Novo Modelo":             "+ Nuevo Modelo",
    "Cadastre os modelos de carretel vazio para que o sistema possa calcular o peso real de filamento disponível.":
        "Registra los modelos de carrete vacío para que el sistema calcule el peso real de filamento disponible.",
    "Tara (g)":                  "Tara (g)",
    "Nenhum modelo cadastrado":  "Ningún modelo registrado",
    "Editar Modelo":             "Editar Modelo",
    "Novo Modelo":               "Nuevo Modelo",
    "Novo Modelo de Carretel":   "Nuevo Modelo de Carrete",
    "ex: Bambu Lab Standard 1kg": "ej.: Bambu Lab Standard 1kg",
    "Peso do Carretel Vazio (g)": "Peso del Carrete Vacío (g)",
    "ex: 250":                   "ej.: 250",

    # ── Flash / mensagens do servidor ────────────────────────────────────────
    "Sessão expirada ou token inválido. Tente novamente.": "Sesión expirada o token inválido. Inténtalo de nuevo.",
    "Muitas tentativas. Aguarde {min} minutos e tente novamente.": "Demasiados intentos. Espera {min} minutos e inténtalo de nuevo.",
    "Usuário ou senha incorretos": "Usuario o contraseña incorrectos",
    "Filamento cadastrado com sucesso": "Filamento registrado con éxito",
    "Cor":                  "Color",
    "Cadastrar rolo":       "Registrar bobina",
    "Deseja cadastrar um rolo deste filamento agora?": "¿Registrar una bobina de este filamento ahora?",
    "Sim, cadastrar rolo":  "Sí, registrar bobina",
    "Filamento atualizado": "Filamento actualizado",
    "Filamento duplicado — editando cópia": "Filamento duplicado — editando copia",
    "Filamento removido": "Filamento eliminado",
    "Filamento possui spools associados": "El filamento tiene bobinas asociadas",
    "Modelo de carretel cadastrado": "Modelo de carrete registrado",
    "Modelo atualizado": "Modelo actualizado",
    "Modelo removido": "Modelo eliminado",
    "Modelo em uso por spools existentes": "Modelo en uso por bobinas existentes",
    "Rolo cadastrado com sucesso": "Bobina registrada con éxito",
    "{n} rolos cadastrados (SP-{first} a SP-{last})": "{n} bobinas registradas (SP-{first} a SP-{last})",
    "Rolo SP-{code} excluído": "Bobina SP-{code} eliminada",
    "Rolo atualizado": "Bobina actualizada",
    "Rolo marcado como finalizado": "Bobina marcada como finalizada",
    "Expanda o grupo e pese o rolo pelo SP da etiqueta": "Expande el grupo y pesa la bobina por el SP de la etiqueta",
    "Expanda o grupo para editar um rolo": "Expande el grupo para editar una bobina",
    "Expanda o grupo para excluir um rolo": "Expande el grupo para eliminar una bobina",
    "Finalizar {n} rolos?": "¿Finalizar {n} bobinas?",
    "{n} rolos finalizados": "{n} bobinas finalizadas",
    "Abre a página do filamento, com todos os rolos dele": "Abre la página del filamento, con todas sus bobinas",
    "Adiciona os {n} rolos do grupo à fila de etiquetas": "Agrega las {n} bobinas del grupo a la cola de etiquetas",
    "Remove os {n} rolos do grupo da fila de etiquetas": "Quita las {n} bobinas del grupo de la cola de etiquetas",
    "Cadastra mais rolos iguais a estes (quantidade começa em 1)": "Registra más bobinas iguales a estas (la cantidad empieza en 1)",
    "Finaliza os {n} rolos do grupo (pede confirmação)": "Finaliza las {n} bobinas del grupo (pide confirmación)",
    "Peso bruto ({g:.0f}g) menor que tara ({t:.0f}g). Verifique.": "Peso bruto ({g:.0f}g) menor que la tara ({t:.0f}g). Verifica.",
    "Peso registrado: {n:.0f}g de filamento": "Peso registrado: {n:.0f}g de filamento",
    "Valor inválido": "Valor inválido",
    "Código de rolo inválido": "Código de bobina inválido",
    "Rolo SP-{code} não encontrado": "Bobina SP-{code} no encontrada",
    "Peso bruto inválido": "Peso bruto inválido",
    "SP-{code} — {n:.0f}g de filamento (bruto {g:.0f}g − tara {t:.0f}g)": "SP-{code} — {n:.0f}g de filamento (bruto {g:.0f}g − tara {t:.0f}g)",
    "Adicionado à fila de impressão": "Agregado a la cola de impresión",
    "{n} rolo(s) adicionado(s) à fila de impressão": "{n} bobina(s) agregada(s) a la cola de impresión",
    "Fila vazia": "Cola vacía",
    "{n} rolo(s) removido(s) da fila": "{n} bobina(s) eliminada(s) de la cola",
    "Fila limpa": "Cola vaciada",
    "Usuário e senha são obrigatórios": "Usuario y contraseña son obligatorios",
    "Usuário já existe": "El usuario ya existe",
    "Usuário {u} criado": "Usuario {u} creado",
    "Senha não pode ser vazia": "La contraseña no puede estar vacía",
    "A senha precisa ter pelo menos {n} caracteres": "La contraseña debe tener al menos {n} caracteres",
    "Senha atualizada": "Contraseña actualizada",
    "Você não pode deletar seu próprio usuário": "No puedes eliminar tu propio usuario",
    "Usuário removido": "Usuario eliminado",
    "Marca e domínio são obrigatórios": "Marca y dominio son obligatorios",
    "Logo de '{brand}' baixado com sucesso": "Logo de '{brand}' descargado con éxito",
    "Não foi possível baixar o logo via Clearbit para '{domain}'": "No se pudo descargar el logo vía Clearbit para '{domain}'",
    "Selecione um arquivo": "Selecciona un archivo",
    "Arquivo inválido": "Archivo inválido",
    "Formato não suportado (PNG, JPG ou WEBP)": "Formato no soportado (PNG, JPG o WEBP)",
    "Logo de '{brand}' salvo": "Logo de '{brand}' guardado",
    "Configurações salvas": "Ajustes guardados",
    "Selecione um arquivo de backup (.zip)": "Selecciona un archivo de copia (.zip)",
    "Arquivo inválido — não é um .zip de backup": "Archivo inválido — no es un .zip de copia",
    "Backup inválido: spool.db ausente no arquivo": "Copia inválida: falta spool.db en el archivo",
    "Backup inválido: o banco não tem a estrutura do Spool Control": "Copia inválida: la base no tiene la estructura de Spool Control",
    "Backup restaurado com sucesso ({n} logo(s)). Recomendado sair e entrar novamente.": "Copia restaurada con éxito ({n} logo(s)). Se recomienda cerrar sesión y volver a entrar.",

    # ── 2FA (verificación en dos pasos) ──────────────────────────────────────
    "Verificação em duas etapas":     "Verificación en dos pasos",
    "Verificar":                      "Verificar",
    "Cancelar":                       "Cancelar",
    "Código de verificação":          "Código de verificación",
    "Código inválido":                "Código inválido",
    "Digite o código de 6 dígitos do seu app autenticador, ou um código de recuperação.":
        "Introduce el código de 6 dígitos de tu app autenticadora, o un código de recuperación.",
    "Verificação em duas etapas ativada":   "Verificación en dos pasos activada",
    "Verificação em duas etapas desativada": "Verificación en dos pasos desactivada",
    "Novos códigos de recuperação gerados": "Nuevos códigos de recuperación generados",
    "Sessão expirada. Tente novamente.":    "Sesión expirada. Inténtalo de nuevo.",
    "Códigos de recuperação":               "Códigos de recuperación",
    "Guarde estes códigos em local seguro. Cada um serve UMA vez se você perder o acesso ao app autenticador. Eles NÃO serão mostrados novamente.":
        "Guarda estos códigos en un lugar seguro. Cada uno sirve UNA vez si pierdes el acceso a tu app autenticadora. NO se mostrarán de nuevo.",
    "A verificação em duas etapas está ativa nesta conta.":
        "La verificación en dos pasos está activa en esta cuenta.",
    "Códigos de recuperação restantes:":    "Códigos de recuperación restantes:",
    "Regenerar códigos de recuperação":     "Regenerar códigos de recuperación",
    "Gera 8 códigos novos e invalida os antigos. Use se acabaram ou se você os perdeu.":
        "Genera 8 códigos nuevos e invalida los anteriores. Úsalo si se agotaron o los perdiste.",
    "Regenerar":                            "Regenerar",
    "Desativar 2FA":                        "Desactivar 2FA",
    "Adicione uma camada extra de segurança ao login: além da senha, será pedido um código gerado por um app autenticador (Google Authenticator, Authy, FreeOTP…).":
        "Añade una capa extra de seguridad al inicio de sesión: además de la contraseña, se pedirá un código generado por una app autenticadora (Google Authenticator, Authy, FreeOTP…).",
    "Ativar verificação em duas etapas":    "Activar verificación en dos pasos",
    "Escaneie o QR Code abaixo com o seu app autenticador.":
        "Escanea el código QR de abajo con tu app autenticadora.",
    "Digite o código de 6 dígitos exibido pelo app para confirmar.":
        "Introduce el código de 6 dígitos que muestra la app para confirmar.",
    "Não consegue escanear? Use esta chave:": "¿No puedes escanear? Usa esta clave:",
    "Ativar":                               "Activar",
    "Copiar códigos":                       "Copiar códigos",
    "Copiado!":                             "¡Copiado!",
    "Proteja sua conta com verificação em duas etapas":
        "Protege tu cuenta con verificación en dos pasos",
    "Você pode ativar agora ou depois, na sua conta.":
        "Puedes activarla ahora o más tarde, en tu cuenta.",
    "Agora não":                            "Ahora no",
    "Ativar agora":                         "Activar ahora",

    # ── Color buckets (stats) ────────────────────────────────────────────────
    "Preto":    "Negro",
    "Branco":   "Blanco",
    "Cinza":    "Gris",
    "Vermelho": "Rojo",
    "Laranja":  "Naranja",
    "Amarelo":  "Amarillo",
    "Verde":    "Verde",
    "Ciano":    "Cian",
    "Azul":     "Azul",
    "Roxo":     "Morado",
    "Rosa":     "Rosa",
    "Marrom":   "Marrón",
    # ── Passkeys (2FA) ──
    "Passkeys (Face ID / Touch ID)": "Passkeys (Face ID / Touch ID)",
    "Confirme o login com Face ID, Touch ID ou o desbloqueio do aparelho em vez de digitar o código. O código do app autenticador continua funcionando.": "Confirma el inicio de sesión con Face ID, Touch ID o el desbloqueo del dispositivo en lugar de escribir el código. El código de la app autenticadora sigue funcionando.",
    "Criada em": "Creada el",
    "Último uso": "Último uso",
    "Remover esta passkey?": "¿Quitar esta passkey?",
    "Nome (opcional)": "Nombre (opcional)",
    "Adicionar passkey": "Añadir passkey",
    "Cadastro cancelado.": "Registro cancelado.",
    "Esta passkey já está registrada.": "Esta passkey ya está registrada.",
    "Este navegador não suporta passkeys (é preciso HTTPS).": "Este navegador no admite passkeys (se necesita HTTPS).",
    "Não foi possível registrar a passkey.": "No se pudo registrar la passkey.",
    "Isto também remove todas as suas passkeys.": "Esto también elimina todas tus passkeys.",
    "Verificação cancelada.": "Verificación cancelada.",
    "Não foi possível usar a passkey. Use o código abaixo.": "No se pudo usar la passkey. Usa el código de abajo.",
    "Entrar com Face ID / passkey": "Entrar con Face ID / passkey",
    "ou": "o",
    "Passkey": "Passkey",
    "Não autorizado": "No autorizado",
    "Ative a verificação em duas etapas antes de adicionar uma passkey.": "Activa la verificación en dos pasos antes de añadir una passkey.",
    "Passkey não encontrada.": "Passkey no encontrada.",
    "Nenhuma passkey registrada.": "Ninguna passkey registrada.",
    "Passkey inválida": "Passkey no válida",
}

# PT-BR: só os termos que mudam em relação ao texto-fonte (Spool → Rolo).
_PT = {
    "Spools":               "Rolos",
    "Spool":                "Rolo",
    "Spools Ativos":        "Rolos Ativos",
    "Nenhum spool encontrado": "Nenhum rolo encontrado",
    "Nenhum spool cadastrado": "Nenhum rolo cadastrado",
    "+ Novo Spool":         "+ Novo Rolo",
    "Novo Spool":           "Novo Rolo",
    "Editar Spool":         "Editar Rolo",
    "Finalizar Spool":      "Finalizar Rolo",
    "Marcar spool como finalizado?": "Marcar rolo como finalizado?",
    "Filtrar por Spool":    "Filtrar por Rolo",
    "Todos os spools":      "Todos os rolos",
    "Nenhum spool abaixo do limite configurado.": "Nenhum rolo abaixo do limite configurado.",
    "Código do Spool":      "Código do Rolo",
    "Ver todos os spools":  "Ver todos os rolos",
    "Adicione spools pela página de detalhe ou ao cadastrar um novo.":
        "Adicione rolos pela página de detalhe ou ao cadastrar um novo.",
    "Use a barra de busca no topo para pesquisar spools e filamentos.":
        "Use a barra de busca no topo para pesquisar rolos e filamentos.",
    "Detalhe do Spool":     "Detalhe do Rolo",
    "spool(s) vinculado(s) — remova-os antes de excluir":
        "rolo(s) vinculado(s) — remova-os antes de excluir",
}

_EN["Versão demonstrativa"] = "Demo version"
_EN["Os dados são reiniciados diariamente. Senha e criação de usuários não estão disponíveis."] = \
    "Data is reset daily. Password changes and user creation are not available."
_EN["Função desabilitada na versão demonstrativa."] = "This feature is disabled in the demo version."
_EN["Configurações bloqueadas na versão demonstrativa."] = "Settings are locked in the demo version."
_EN["Bloqueado na versão demonstrativa."] = "Locked in the demo version."
_EN["(logo não baixado na versão demonstrativa)"] = "(logo not downloaded in the demo version)"

_ES["Versão demonstrativa"] = "Versión de demostración"
_ES["Os dados são reiniciados diariamente. Senha e criação de usuários não estão disponíveis."] = \
    "Los datos se reinician diariamente. El cambio de contraseña y la creación de usuarios no están disponibles."
_ES["Função desabilitada na versão demonstrativa."] = "Esta función está deshabilitada en la versión de demostración."
_ES["Configurações bloqueadas na versão demonstrativa."] = "La configuración está bloqueada en la versión de demostración."
_ES["Bloqueado na versão demonstrativa."] = "Bloqueado en la versión de demostración."
_ES["(logo não baixado na versão demonstrativa)"] = "(logo no descargado en la versión de demostración)"

# ── Troca de senha (self-service / obrigatória no 1º login) ──────────────────
_EN["Trocar senha"] = "Change password"
_EN["Senha atual"] = "Current password"
_EN["Confirmar nova senha"] = "Confirm new password"
_EN["Salvar nova senha"] = "Save new password"
_EN["Senha atual incorreta"] = "Current password is incorrect"
_EN["As senhas não coincidem"] = "Passwords do not match"
_EN["A nova senha deve ser diferente da atual"] = "The new password must be different from the current one"
_EN["Senha alterada com sucesso"] = "Password changed successfully"
_EN["Por segurança, defina uma senha própria antes de continuar."] = \
    "For security, set your own password before continuing."

_ES["Trocar senha"] = "Cambiar contraseña"
_ES["Senha atual"] = "Contraseña actual"
_ES["Confirmar nova senha"] = "Confirmar nueva contraseña"
_ES["Salvar nova senha"] = "Guardar nueva contraseña"
_ES["Senha atual incorreta"] = "La contraseña actual es incorrecta"
_ES["As senhas não coincidem"] = "Las contraseñas no coinciden"
_ES["A nova senha deve ser diferente da atual"] = "La nueva contraseña debe ser diferente de la actual"
_ES["Senha alterada com sucesso"] = "Contraseña cambiada con éxito"
_ES["Por segurança, defina uma senha própria antes de continuar."] = \
    "Por seguridad, establece tu propia contraseña antes de continuar."

# ── Backup agendado ──────────────────────────────────────────────────────────
_EN["Backup"] = "Backup"
_EN["Pasta de backup externa"] = "External backup folder"
_EN["Caminho no servidor (ex.: disco/rede montado). O backup diário sempre grava localmente; se esta pasta estiver definida, uma cópia também é gravada aqui. Se não for possível gravar, um alerta aparece nesta página."] = \
    "Path on the server (e.g. a mounted disk/network share). The daily backup always writes locally; if this folder is set, a copy is also written here. If writing fails, an alert appears on this page."
_EN["Pasta de backup externa não é gravável: {e}"] = "External backup folder is not writable: {e}"
_EN["Backups automáticos (diários)"] = "Automatic backups (daily)"
_EN["Horário do backup automático"] = "Automatic backup time"
_EN["Hora local do servidor em que o backup diário é gerado. A rotação continua sendo um arquivo por dia da semana — só muda o instante da gravação."] = \
    "Server local time at which the daily backup is generated. The rotation is still one file per weekday — only the moment it is written changes."
_EN["O sistema mantém um backup por dia da semana (7 no total), sobrescrevendo o do mesmo dia a cada semana."] = \
    "The system keeps one backup per weekday (7 total), overwriting the same weekday each week."
_EN["Cópia externa em:"] = "External copy at:"
_EN["Data"] = "Date"
_EN["Tamanho"] = "Size"
_EN["ainda não gerado"] = "not generated yet"
_EN["Restaurar"] = "Restore"
_EN["Backup local não encontrado"] = "Local backup not found"
_EN["Falha ao restaurar o backup"] = "Failed to restore the backup"
_EN["O último backup automático falhou."] = "The last automatic backup failed."
_EN["Backup local OK, mas a cópia para a pasta externa falhou."] = "Local backup OK, but the copy to the external folder failed."

_ES["Backup"] = "Copia de seguridad"
_ES["Pasta de backup externa"] = "Carpeta de backup externa"
_ES["Caminho no servidor (ex.: disco/rede montado). O backup diário sempre grava localmente; se esta pasta estiver definida, uma cópia também é gravada aqui. Se não for possível gravar, um alerta aparece nesta página."] = \
    "Ruta en el servidor (p. ej. un disco/red montado). El backup diario siempre se guarda localmente; si esta carpeta está definida, también se guarda una copia aquí. Si no se puede escribir, aparece una alerta en esta página."
_ES["Pasta de backup externa não é gravável: {e}"] = "La carpeta de backup externa no es escribible: {e}"
_ES["Backups automáticos (diários)"] = "Backups automáticos (diarios)"
_ES["Horário do backup automático"] = "Hora del backup automático"
_ES["Hora local do servidor em que o backup diário é gerado. A rotação continua sendo um arquivo por dia da semana — só muda o instante da gravação."] = \
    "Hora local del servidor en que se genera el backup diario. La rotación sigue siendo un archivo por día de la semana — solo cambia el momento de la escritura."
_ES["O sistema mantém um backup por dia da semana (7 no total), sobrescrevendo o do mesmo dia a cada semana."] = \
    "El sistema mantiene un backup por día de la semana (7 en total), sobrescribiendo el del mismo día cada semana."
_ES["Cópia externa em:"] = "Copia externa en:"
_ES["Data"] = "Fecha"
_ES["Tamanho"] = "Tamaño"
_ES["ainda não gerado"] = "aún no generado"
_ES["Restaurar"] = "Restaurar"
_ES["Backup local não encontrado"] = "Backup local no encontrado"
_ES["Falha ao restaurar o backup"] = "No se pudo restaurar el backup"
_ES["O último backup automático falhou."] = "El último backup automático falló."
_ES["Backup local OK, mas a cópia para a pasta externa falhou."] = "Backup local OK, pero la copia a la carpeta externa falló."

# ── Integrações / API keys ───────────────────────────────────────────────────
_EN["Integrações"] = "Integrations"
_EN["Chave de API"] = "API key"
_EN["leitura + escrita"] = "read + write"
_EN["somente leitura"] = "read-only"
_EN["habilitada"] = "enabled"
_EN["desabilitada"] = "disabled"
_EN["Habilitar"] = "Enable"
_EN["Desabilitar"] = "Disable"
_EN["Revelar"] = "Reveal"
_EN["Copiar"] = "Copy"
_EN["Último uso:"] = "Last used:"
_EN["Nunca usada"] = "Never used"
_EN["Gerar nova chave"] = "Generate new key"
_EN["Gerar uma nova chave invalida a atual desta integração. Continuar?"] = \
    "Generating a new key invalidates the current one for this integration. Continue?"
_EN["Endpoints (somente leitura)"] = "Endpoints (read-only)"
_EN["Use estes endpoints no Home Assistant (plataforma REST). Passo a passo e exemplos de configuração em"] = \
    "Use these endpoints in Home Assistant (REST platform). Step-by-step and config examples in"
_EN["Configuração na balança SpoolmanScale"] = "SpoolmanScale scale setup"
_EN["Backend: Spoolman."] = "Backend: Spoolman."
_EN["URL base:"] = "Base URL:"
_EN["Chave de API: cole a chave acima."] = "API key: paste the key above."
_EN["Detalhes do que a API oferece em"] = "What the API offers, in detail:"
_EN["Integração desconhecida"] = "Unknown integration"
_EN["Nova chave gerada. Atualize a configuração da integração."] = \
    "New key generated. Update the integration's configuration."
_EN["Integração habilitada"] = "Integration enabled"
_EN["Integração desabilitada"] = "Integration disabled"

_ES["Integrações"] = "Integraciones"
_ES["Chave de API"] = "Clave de API"
_ES["leitura + escrita"] = "lectura + escritura"
_ES["somente leitura"] = "solo lectura"
_ES["habilitada"] = "habilitada"
_ES["desabilitada"] = "deshabilitada"
_ES["Habilitar"] = "Habilitar"
_ES["Desabilitar"] = "Deshabilitar"
_ES["Revelar"] = "Revelar"
_ES["Copiar"] = "Copiar"
_ES["Último uso:"] = "Último uso:"
_ES["Nunca usada"] = "Nunca usada"
_ES["Gerar nova chave"] = "Generar nueva clave"
_ES["Gerar uma nova chave invalida a atual desta integração. Continuar?"] = \
    "Generar una nueva clave invalida la actual de esta integración. ¿Continuar?"
_ES["Endpoints (somente leitura)"] = "Endpoints (solo lectura)"
_ES["Use estes endpoints no Home Assistant (plataforma REST). Passo a passo e exemplos de configuração em"] = \
    "Usa estos endpoints en Home Assistant (plataforma REST). Paso a paso y ejemplos de configuración en"
_ES["Configuração na balança SpoolmanScale"] = "Configuración en la balanza SpoolmanScale"
_ES["Backend: Spoolman."] = "Backend: Spoolman."
_ES["URL base:"] = "URL base:"
_ES["Chave de API: cole a chave acima."] = "Clave de API: pega la clave de arriba."
_ES["Detalhes do que a API oferece em"] = "Detalles de lo que ofrece la API:"
_ES["Integração desconhecida"] = "Integración desconocida"
_ES["Nova chave gerada. Atualize a configuração da integração."] = \
    "Nueva clave generada. Actualiza la configuración de la integración."
_ES["Integração habilitada"] = "Integración habilitada"
_ES["Integração desabilitada"] = "Integración deshabilitada"

_EN["A atualização está demorando. Recarregue a página em instantes."] = \
    "The update is taking a while. Please reload the page shortly."
_ES["A atualização está demorando. Recarregue a página em instantes."] = \
    "La actualización está tardando. Vuelve a cargar la página en un momento."
_EN["A atualização falhou — o serviço continua na versão atual."] = \
    "The update failed — the service is still on the current version."
_ES["A atualização falhou — o serviço continua na versão atual."] = \
    "La actualización falló — el servicio sigue en la versión actual."

# ── Detalhe do spool / fila de impressão / pesagem rápida (i18n completa) ─────
_EN["Detalhes"] = "Details"
_EN["Ver filamento"] = "View filament"
_EN["Registrar peso"] = "Record weight"
_EN["Etiqueta PDF"] = "PDF label"
_EN["Na fila"] = "In queue"
_EN["+ Fila"] = "+ Queue"
_EN["Registrado por"] = "Recorded by"
_EN["Não"] = "No"
_EN["restante"] = "remaining"
_EN["Carretel"] = "Empty spool"
_EN["Fila de Impressão"] = "Print queue"
_EN["Pesado em"] = "Weighed on"
_EN["Sim, adicionar"] = "Yes, add"
_EN["Imprimir direto na Niimbot (Bluetooth)"] = "Print directly on Niimbot (Bluetooth)"
_EN["Imprimir a fila direto na Niimbot (Bluetooth)"] = "Print the queue directly on Niimbot (Bluetooth)"
_EN["Peso do carretel vazio"] = "Empty spool weight"
_EN["Tara (g)"] = "Tare (g)"
_EN["Compra"] = "Purchase"
_EN["Não pesado ainda"] = "Not weighed yet"
_EN["não pesado"] = "not weighed"
_EN["Remover da fila de impressão"] = "Remove from print queue"
_EN["Adicionar à fila de impressão"] = "Add to print queue"
_EN["Deseja adicionar"] = "Add"
_EN["à fila de impressão de etiquetas?"] = "to the label print queue?"
_EN["Remover todos da fila"] = "Remove all from queue"
_EN["Adicionar todos à fila"] = "Add all to queue"
_EN["SP-0001 ou 1"] = "SP-0001 or 1"
_EN["ex: 1150"] = "e.g. 1150"

_ES["Detalhes"] = "Detalles"
_ES["Ver filamento"] = "Ver filamento"
_ES["Registrar peso"] = "Registrar peso"
_ES["Etiqueta PDF"] = "Etiqueta PDF"
_ES["Na fila"] = "En cola"
_ES["+ Fila"] = "+ Cola"
_ES["Registrado por"] = "Registrado por"
_ES["Não"] = "No"
_ES["restante"] = "restante"
_ES["Carretel"] = "Carrete"
_ES["Fila de Impressão"] = "Cola de impresión"
_ES["Pesado em"] = "Pesado el"
_ES["Sim, adicionar"] = "Sí, agregar"
_ES["Imprimir direto na Niimbot (Bluetooth)"] = "Imprimir directo en Niimbot (Bluetooth)"
_ES["Imprimir a fila direto na Niimbot (Bluetooth)"] = "Imprimir la cola directo en Niimbot (Bluetooth)"
_ES["Peso do carretel vazio"] = "Peso del carrete vacío"
_ES["Tara (g)"] = "Tara (g)"
_ES["Compra"] = "Compra"
_ES["Não pesado ainda"] = "Aún no pesado"
_ES["não pesado"] = "sin pesar"
_ES["Remover da fila de impressão"] = "Quitar de la cola de impresión"
_ES["Adicionar à fila de impressão"] = "Agregar a la cola de impresión"
_ES["Deseja adicionar"] = "Agregar"
_ES["à fila de impressão de etiquetas?"] = "a la cola de impresión de etiquetas?"
_ES["Remover todos da fila"] = "Quitar todos de la cola"
_ES["Adicionar todos à fila"] = "Agregar todos a la cola"
_ES["SP-0001 ou 1"] = "SP-0001 o 1"
_ES["ex: 1150"] = "ej: 1150"

_EN["Voltar à lista"] = "Back to list"
_EN["Rolo anterior"] = "Previous spool"
_EN["Próximo rolo"] = "Next spool"
_EN["Filamento anterior"] = "Previous filament"
_EN["Próximo filamento"] = "Next filament"
_ES["Voltar à lista"] = "Volver a la lista"
_ES["Rolo anterior"] = "Bobina anterior"
_ES["Próximo rolo"] = "Bobina siguiente"
_ES["Filamento anterior"] = "Filamento anterior"
_ES["Próximo filamento"] = "Filamento siguiente"

# ── Admin → Sobre ──────────────────────────────────────────────────────────
_EN["Sobre"] = "About"
_EN["Sobre o Spool Control"] = "About Spool Control"
_EN["O Spool Control foi criado para facilitar o catálogo e o controle de estoque de filamentos de impressão 3D. Ele registra cada rolo — marca, material, cor e peso —, acompanha o consumo por pesagem e gera etiquetas com QR code para identificar os rolos na prateleira."] = \
    "Spool Control was created to make cataloging and stock control of 3D-printing filaments easier. It records every spool — brand, material, color and weight —, tracks consumption by weighing, and generates QR-code labels to identify spools on the shelf."
_EN["Projeto aberto"] = "Open project"
_EN["O código-fonte é público e está licenciado sob a"] = "The source code is public and licensed under the"
_EN["licença MIT"] = "MIT license"
_EN["qualquer pessoa pode usar, estudar, modificar e redistribuir."] = "anyone may use, study, modify and redistribute it."
_EN["Código-fonte"] = "Source code"
_EN["Suporte"] = "Support"

_ES["Sobre"] = "Acerca de"
_ES["Sobre o Spool Control"] = "Acerca de Spool Control"
_ES["O Spool Control foi criado para facilitar o catálogo e o controle de estoque de filamentos de impressão 3D. Ele registra cada rolo — marca, material, cor e peso —, acompanha o consumo por pesagem e gera etiquetas com QR code para identificar os rolos na prateleira."] = \
    "Spool Control fue creado para facilitar el catálogo y el control de stock de filamentos de impresión 3D. Registra cada bobina — marca, material, color y peso —, hace seguimiento del consumo mediante pesaje y genera etiquetas con código QR para identificar las bobinas en el estante."
_ES["Projeto aberto"] = "Proyecto abierto"
_ES["O código-fonte é público e está licenciado sob a"] = "El código fuente es público y está licenciado bajo la"
_ES["licença MIT"] = "licencia MIT"
_ES["qualquer pessoa pode usar, estudar, modificar e redistribuir."] = "cualquier persona puede usarlo, estudiarlo, modificarlo y redistribuirlo."
_ES["Código-fonte"] = "Código fuente"
_ES["Suporte"] = "Soporte"

# ── Relatório: Histórico de Consumo ─────────────────────────────────────────
_EN["Histórico de Consumo"] = "Consumption History"
_EN["Rolos gastos"] = "Spools used up"
_EN["Filamento consumido"] = "Filament consumed"
_EN["Período coberto"] = "Period covered"
_EN["Período"] = "Period"
_EN["Últimos 12 meses"] = "Last 12 months"
_EN["Tudo"] = "All time"
_EN["O total em kg só enxerga rolos que foram pesados: o consumo é medido pela diferença entre duas pesagens do mesmo rolo. Um rolo que nunca foi pesado entra na contagem de rolos, mas não soma nada aos kg. Meses marcados com ≈ têm rolos cuja data de término foi estimada a partir da última pesagem, e não medida."] = \
    "The kg total only sees spools that were weighed: consumption is measured as the difference between two weighings of the same spool. A spool that was never weighed is counted among the spools but adds nothing to the kg. Months marked with ≈ contain spools whose finish date was estimated from the last weighing instead of measured."
_EN["Por mês"] = "By month"
_EN["Mês"] = "Month"
_EN["Rolos finalizados"] = "Spools finished"
_EN["Consumido (kg)"] = "Consumed (kg)"
_EN["{n} com data estimada a partir da última pesagem"] = "{n} with a date estimated from the last weighing"
_EN["Sem data"] = "No date"
_EN["Finalizados sem nenhuma pesagem — não há como situá-los num mês."] = \
    "Finished without a single weighing — there is no way to place them in a month."
_EN["Por material"] = "By material"
_EN["Por marca"] = "By brand"

# Rótulos de valor vazio nos relatórios. Vivem no template (nunca na camada de
# dados) e o `_()` envolve só o literal, nunca o valor vindo do banco.
_EN["(sem material)"] = "(no material)"
_EN["(sem marca)"] = "(no brand)"
_EN["(sem local)"] = "(no location)"

_ES["Histórico de Consumo"] = "Historial de Consumo"
_ES["Rolos gastos"] = "Bobinas gastadas"
_ES["Filamento consumido"] = "Filamento consumido"
_ES["Período coberto"] = "Período cubierto"
_ES["Período"] = "Período"
_ES["Últimos 12 meses"] = "Últimos 12 meses"
_ES["Tudo"] = "Todo"
_ES["O total em kg só enxerga rolos que foram pesados: o consumo é medido pela diferença entre duas pesagens do mesmo rolo. Um rolo que nunca foi pesado entra na contagem de rolos, mas não soma nada aos kg. Meses marcados com ≈ têm rolos cuja data de término foi estimada a partir da última pesagem, e não medida."] = \
    "El total en kg solo ve bobinas que fueron pesadas: el consumo se mide por la diferencia entre dos pesadas de la misma bobina. Una bobina que nunca fue pesada entra en el conteo de bobinas, pero no suma nada a los kg. Los meses marcados con ≈ tienen bobinas cuya fecha de término fue estimada a partir de la última pesada, no medida."
_ES["Por mês"] = "Por mes"
_ES["Mês"] = "Mes"
_ES["Rolos finalizados"] = "Bobinas finalizadas"
_ES["Consumido (kg)"] = "Consumido (kg)"
_ES["{n} com data estimada a partir da última pesagem"] = "{n} con fecha estimada a partir de la última pesada"
_ES["Sem data"] = "Sin fecha"
_ES["Finalizados sem nenhuma pesagem — não há como situá-los num mês."] = \
    "Finalizadas sin ninguna pesada — no hay forma de ubicarlas en un mes."
_ES["Por material"] = "Por material"
_ES["Por marca"] = "Por marca"

_ES["(sem material)"] = "(sin material)"
_ES["(sem marca)"] = "(sin marca)"
_ES["(sem local)"] = "(sin ubicación)"

# ── v1.40.0: adicionar mais iguais ───────────────────────────────────────────
_EN["Adicionar mais iguais"] = "Add more like this"
_EN["Copiando dados de {code}"] = "Copying data from {code}"
_ES["Adicionar mais iguais"] = "Agregar más iguales"
_ES["Copiando dados de {code}"] = "Copiando datos de {code}"

# ── finalizar pelo detalhe ───────────────────────────────────────────────────
_EN.setdefault('Finalizar rolo', 'Finish spool')
_ES.setdefault('Finalizar rolo', 'Finalizar bobina')
_EN.setdefault('Filamento restante que será baixado:', 'Remaining filament to be written off:')
_ES.setdefault('Filamento restante que será baixado:', 'Filamento restante que se dará de baja:')
_EN.setdefault('de', 'of')
_ES.setdefault('de', 'de')
_EN.setdefault('Rolo nunca pesado: não há peso restante registrado.', 'Spool never weighed: no remaining weight recorded.')
_ES.setdefault('Rolo nunca pesado: não há peso restante registrado.', 'Bobina nunca pesada: no hay peso restante registrado.')
_EN.setdefault('O rolo sai da lista de ativos (só aparece em "Ver finalizados") e não poderá mais ser pesado.', 'The spool leaves the active list (only shown under "Ver finalizados") and can no longer be weighed.')
_ES.setdefault('O rolo sai da lista de ativos (só aparece em "Ver finalizados") e não poderá mais ser pesado.', 'La bobina sale de la lista de activas (solo aparece en "Ver finalizados") y ya no se podrá pesar.')
_EN.setdefault('Este rolo está na fila de impressão de etiquetas.', 'This spool is in the label print queue.')
_ES.setdefault('Este rolo está na fila de impressão de etiquetas.', 'Esta bobina está en la cola de impresión de etiquetas.')
_EN.setdefault('Cancelar', 'Cancel')
_ES.setdefault('Cancelar', 'Cancelar')
_EN.setdefault('Sim, finalizar', 'Yes, finish')
_ES.setdefault('Sim, finalizar', 'Sí, finalizar')

# ── finalizar pelo scanner de QR ─────────────────────────────────────────────
_EN.setdefault('Restante que será baixado:', 'Remaining to be written off:')
_ES.setdefault('Restante que será baixado:', 'Restante que se dará de baja:')
_EN.setdefault('Rolo finalizado', 'Spool finished')
_ES.setdefault('Rolo finalizado', 'Bobina finalizada')
_EN.setdefault('Rolo já finalizado', 'Spool already finished')
_ES.setdefault('Rolo já finalizado', 'Bobina ya finalizada')
_EN.setdefault('Não foi possível finalizar o rolo.', 'Could not finish the spool.')
_ES.setdefault('Não foi possível finalizar o rolo.', 'No se pudo finalizar la bobina.')

_TABLES = {"en": _EN, "es": _ES, "pt": _PT}


# ── In-app help, field popups and the plain-language renames ─────────────────
# (pt key, en, es), so the three can never drift apart.
_HELP = (
    ('Ajuda',
     'Help',
     'Ayuda'),
    ('Procurar na ajuda',
     'Search the help',
     'Buscar en la ayuda'),
    ('Exemplo: tara, etiqueta, câmera',
     'For example: tare, label, camera',
     'Por ejemplo: tara, etiqueta, cámara'),
    ('Nada encontrado. Tente outra palavra.',
     'Nothing found. Try another word.',
     'No hay resultados. Prueba con otra palabra.'),
    ('Nesta página',
     'On this page',
     'En esta página'),
    ('Primeiros passos',
     'Getting started',
     'Primeros pasos'),
    ('Estoque',
     'Stock',
     'Stock'),
    ('Avisos, senha e problemas',
     'Notifications, passwords and troubleshooting',
     'Avisos, contraseña y problemas'),
    ('Para o administrador',
     'For the administrator',
     'Para el administrador'),
    ('Palavras difíceis (glossário)',
     'Glossary',
     'Glosario'),
    ('Por onde eu começo?',
     'Where do I start?',
     '¿Por dónde empiezo?'),
    ('Cadastre primeiro o filamento (o produto) e depois o rolo (cada unidade que você comprou). Para cadastrar, o seu usuário precisa ser Administrador.',
     'Add the filament (the product) first, then the spool (each roll of it that you bought). You need an Administrator account to add things.',
     'Primero añade el filamento (el producto) y después la bobina (cada rollo que compraste). Para añadirlos necesitas una cuenta de Administrador.'),
    ('No menu, toque em “Filamentos” e depois no botão verde “Filamento”, com o sinal +. No celular, o menu abre no botão de três riscos, no alto.',
     'Open “Filaments” in the menu and tap the green “Filament” button with the + sign. On a phone, the menu is behind the three-line button at the top.',
     'En el menú, toca “Filamentos” y después el botón verde “Filamento”, el del signo +. En el teléfono, el menú se abre con el botón de tres rayas de arriba.'),
    ('Preencha “Material” (o tipo de plástico, como PLA ou PETG), “Marca” e “Família” (a linha do produto, como Basic) e toque em “Salvar”.',
     'Fill in “Material” (the type of plastic, such as PLA or PETG), “Brand” and “Family” (the product line, such as Basic), then tap “Save”.',
     'Rellena “Material” (el tipo de plástico, como PLA o PETG), “Marca” y “Familia” (la línea del producto, como Basic) y toca “Guardar”.'),
    ('Quando o sistema perguntar se quer cadastrar um rolo, toque em “Sim, cadastrar rolo”.',
     'When the app asks whether you want to add a spool, tap “Yes, add a spool”.',
     'Cuando el sistema pregunte si quieres registrar una bobina, toca “Sí, registrar bobina”.'),
    ('Confira o “Peso da embalagem (g)”, escolha o carretel vazio se ele estiver na lista e toque em “Salvar”.',
     'Check “Filament weight when new (g)”, pick your empty spool model if it is listed, and tap “Save”.',
     'Revisa el “Peso inicial de filamento (g)”, elige el carrete vacío si está en la lista y toca “Guardar”.'),
    ('O sistema pergunta se quer pôr o rolo na fila de etiquetas. Toque em “Sim, adicionar” se for imprimir a etiqueta.',
     'The app then asks whether to add the spool to the label queue. Tap “Yes, add” if you want to print its label.',
     'El sistema pregunta si quieres poner la bobina en la cola de etiquetas. Toca “Sí, agregar” si vas a imprimir la etiqueta.'),
    ('Qual é a diferença entre filamento, rolo e carretel?',
     'What is the difference between a filament, a spool and an empty spool?',
     '¿Cuál es la diferencia entre filamento, bobina y carrete?'),
    ('Filamento é o produto, por exemplo “PLA preto da marca X”. Rolo é cada unidade que você comprou desse produto, com um código próprio, como SP-0001. Carretel é só a roda vazia, sem o fio.',
     'A filament is a product, such as “black PLA from brand X”. A spool is one roll of it that you own, with its own code, such as SP-0001. An empty spool is the bare reel with no filament on it; the app needs its weight to work out how much filament is left.',
     'El filamento es el producto, por ejemplo “PLA negro de la marca X”. La bobina es cada rollo de ese producto que tienes, con su propio código, como SP-0001. El carrete es solo el soporte de plástico o cartón, sin filamento.'),
    ('Minha marca ou meu material não está na lista. E agora?',
     'My brand or material is not on the list. What do I do?',
     'Mi marca o mi material no está en la lista. ¿Y ahora?'),
    ('Pode digitar: os campos “Marca” e “Material” aceitam um nome novo.',
     'Just type it in: the “Brand” and “Material” fields accept new names.',
     'Escríbelo: los campos “Marca” y “Material” aceptan nombres nuevos.'),
    ('Você também pode tocar em “Importar do catálogo”, no alto da tela de novo filamento, procurar pela marca ou pela cor e tocar no resultado. Confira os campos e toque em “Salvar”.',
     'You can also tap “Import from catalog” at the top of the new filament screen, search by brand or color and tap a result. Check the fields, then tap “Save”.',
     'También puedes tocar “Importar del catálogo”, arriba en la pantalla de nuevo filamento, buscar por marca o color y tocar un resultado. Revisa los campos y toca “Guardar”.'),
    ('Como cadastro mais um rolo de um filamento que já existe?',
     'How do I add another spool of a filament I already have?',
     '¿Cómo registro otra bobina de un filamento que ya tengo?'),
    ('Na tela “Rolos”, toque no botão verde “Rolo”, com o sinal +, escolha o filamento e toque em “Salvar”.',
     'On the “Spools” screen, tap the green “Spool” button with the + sign, choose the filament and tap “Save”.',
     'En la pantalla “Bobinas”, toca el botón verde “Bobina”, el del signo +, elige el filamento y toca “Guardar”.'),
    ('Comprei 5 rolos iguais. Preciso cadastrar um por um?',
     'I bought 5 identical spools. Do I have to add them one by one?',
     'Compré 5 bobinas iguales. ¿Tengo que registrarlas una por una?'),
    ('Não. No campo “Quantidade” da tela de novo rolo, escreva 5 (o máximo é 50). Cada um ganha o seu próprio código.',
     'No. On the new spool screen, type 5 in “Quantity” (up to 50). Each spool gets its own code.',
     'No. En la pantalla de nueva bobina, escribe 5 en “Cantidad” (máximo 50). Cada una recibe su propio código.'),
    ('Se o rolo já está cadastrado, abra a página dele e toque em “Adicionar mais iguais”.',
     'If you have already added the spool, open its page and tap “Add more like this”.',
     'Si la bobina ya está registrada, abre su página y toca “Agregar más iguales”.'),
    ('Como sei quanto filamento ainda tem?',
     'How do I know how much filament is left?',
     '¿Cómo sé cuánto filamento queda?'),
    ('Coloque o rolo inteiro na balança (fio e carretel juntos) e digite o número no sistema. Ele desconta o peso do carretel vazio sozinho.',
     'Put the whole spool on the scale, filament and reel together, and type the reading into the app. It subtracts the weight of the empty reel for you.',
     'Pon la bobina entera en la balanza, filamento y carrete juntos, y escribe en el sistema lo que marca. El sistema resta automáticamente el peso del carrete vacío.'),
    ('Exemplo: a balança marca 1.180 g e o carretel vazio pesa 180 g. Então restam 1.000 g de filamento.',
     'Example: the scale reads 1180 g and the empty spool weighs 180 g, so there are 1000 g of filament left.',
     'Ejemplo: la balanza marca 1180 g y el carrete vacío pesa 180 g. Quedan 1000 g de filamento.'),
    ('Como peso um rolo?',
     'How do I weigh a spool?',
     '¿Cómo peso una bobina?'),
    ('Há três caminhos. Todos pedem um usuário Administrador.',
     'There are three ways. All three need an Administrator account.',
     'Hay tres formas. Todas requieren una cuenta de Administrador.'),
    ('Menu “Pesar”: digite o código do rolo (está na etiqueta) e o peso da balança, e toque em “Registrar Peso”.',
     '“Weigh” menu: type the spool code (printed on the label) and the reading from the scale, then tap “Record Weight”.',
     'Menú “Pesar”: escribe el código de la bobina (está en la etiqueta) y el peso que marca la balanza, y toca “Registrar Peso”.'),
    ('Na página do rolo: toque em “Pesar”, digite o peso e toque em “Salvar Pesagem”.',
     'From the spool page: tap “Weigh”, type the weight and tap “Save weight”.',
     'Desde la página de la bobina: toca “Pesar”, escribe el peso y toca “Guardar Pesaje”.'),
    ('Pela câmera do celular, lendo o QR da etiqueta (veja a pergunta seguinte).',
     'With your phone camera, by scanning the QR code on the label (see the next question).',
     'Con la cámara del teléfono, leyendo el QR de la etiqueta (mira la siguiente pregunta).'),
    ('Como leio o QR da etiqueta e peso sem procurar o rolo?',
     'How do I weigh a spool by scanning its label, without searching for it?',
     '¿Cómo peso una bobina escaneando la etiqueta, sin tener que buscarla?'),
    ('QR é o quadradinho cheio de pontos impresso na etiqueta. A câmera lê e abre o rolo certo.',
     'The QR code is the small square full of dots printed on the label. The camera reads it and opens the matching spool.',
     'El QR es el cuadradito lleno de puntos impreso en la etiqueta. La cámara lo lee y abre la bobina correcta.'),
    ('Toque no ícone de QR, no alto da tela.',
     'Tap the QR icon at the top of the screen.',
     'Toca el icono de QR, arriba en la pantalla.'),
    ('Em “Ao escanear:”, marque “Pesagem”. O aparelho lembra dessa escolha.',
     'Under “On scan:”, choose “Weighing”. Your device remembers this choice.',
     'En “Al escanear:”, marca “Pesaje”. El dispositivo recuerda la elección.'),
    ('Aponte a câmera para o QR.',
     'Point the camera at the QR code.',
     'Apunta la cámara al QR.'),
    ('Digite o número da balança e toque em “Salvar pesagem”.',
     'Type the reading from the scale and tap “Save weight”.',
     'Escribe lo que marca la balanza y toca “Guardar pesaje”.'),
    ('Toque em “Ler próximo” para o rolo seguinte.',
     'Tap “Scan next” to do the next spool.',
     'Toca “Leer siguiente” para pasar a la siguiente bobina.'),
    ('O que é tara? E se eu não souber quanto pesa o carretel vazio?',
     'What is tare? What if I don’t know how much my empty spool weighs?',
     '¿Qué es la tara? ¿Y si no sé cuánto pesa el carrete vacío?'),
    ('Tara é o peso do carretel vazio. O sistema tira esse peso do número da balança para saber quanto é filamento.',
     'Tare is the weight of the empty spool. The app subtracts it from the scale reading to work out how much filament there is.',
     'La tara es el peso del carrete vacío. El sistema lo resta de lo que marca la balanza para saber cuánto es filamento.'),
    ('Se não souber, pese um carretel vazio igual. Depois cadastre em “Carretéis vazios” → “+ Novo Modelo” ou, ao cadastrar o rolo, escolha “Não está na lista (digite o peso)” e digite em “Tara Personalizada (g)”.',
     'If you don’t know it, weigh an identical empty spool. Then add it under “Empty spools” → “+ New Model” or, while adding the spool, choose “Not listed (enter weight)” and type it into “Custom Tare (g)”.',
     'Si no lo sabes, pesa un carrete vacío igual. Luego regístralo en “Carretes vacíos” → “+ Nuevo Modelo” o, al registrar la bobina, elige “No está en la lista (escribe el peso)” y escríbelo en “Tara Personalizada (g)”.'),
    ('Sem nenhum peso de carretel, o plástico é contado como filamento, e o sistema mostra um aviso amarelo.',
     'If there is no empty spool weight at all, the plastic of the reel is counted as filament, and the app shows a yellow warning.',
     'Si no hay ningún peso de carrete vacío, el plástico del carrete se cuenta como filamento y el sistema muestra un aviso amarillo.'),
    ('Apareceu “menor que tara”. O que eu faço?',
     'I got “Gross weight … lower than tare”. What do I do?',
     'Me salió “Peso bruto … menor que la tara”. ¿Qué hago?'),
    ('O número digitado é menor que o peso do carretel vazio, então a pesagem não foi salva.',
     'The number you typed is lower than the weight of the empty spool, so the weighing was not saved.',
     'El número que escribiste es menor que el peso del carrete vacío, así que el pesaje no se guardó.'),
    ('Confira se a balança está zerada e em gramas. Se estiver certa, corrija o carretel do rolo em “Editar”. As pesagens já salvas não mudam quando você corrige a tara.',
     'Check that the scale was zeroed and set to grams. If it was, the empty spool weight is wrong: open the spool, tap “Edit” and correct it. Weighings already saved are not recalculated.',
     'Comprueba que la balanza estuviera en cero y en gramos. Si lo estaba, el peso del carrete vacío está mal: abre la bobina, toca “Editar” y corrígelo. Los pesajes ya guardados no se recalculan.'),
    ('Nunca pesei o rolo. Por que ele aparece cheio?',
     'I have never weighed this spool. Why does it show as full?',
     'Nunca he pesado esta bobina. ¿Por qué aparece llena?'),
    ('Enquanto não há nenhuma pesagem, o sistema usa o “Peso da embalagem (g)”, que é quanto filamento a caixa diz ter, e marca o rolo como “não pesado”.',
     'Until you weigh it, the app uses “Filament weight when new (g)”, the amount of filament stated on the box, and marks the spool as “not weighed”.',
     'Mientras no la peses, el sistema usa el “Peso inicial de filamento (g)”, lo que la caja dice que trae, y marca la bobina como “sin pesar”.'),
    ('Como imprimo a etiqueta de um rolo?',
     'How do I print a spool label?',
     '¿Cómo imprimo la etiqueta de una bobina?'),
    ('Na página do rolo, toque em “Etiqueta PDF”. Abre um arquivo que você imprime em qualquer impressora. O tamanho da etiqueta é definido pelo administrador.',
     'On the spool page, tap “PDF label”. It opens a file you can print on any printer. The administrator sets the label size.',
     'En la página de la bobina, toca “Etiqueta PDF”. Se abre un archivo que puedes imprimir en cualquier impresora. El tamaño de la etiqueta lo define el administrador.'),
    ('Como imprimo várias etiquetas de uma vez?',
     'How do I print several labels at once?',
     '¿Cómo imprimo varias etiquetas de una vez?'),
    ('Junte os rolos na fila: toque em “+ Fila” na página do rolo, ou no ícone de impressora na lista de rolos. O botão “Todos” coloca na fila todos os rolos que aparecem na tela.',
     'Add spools to the queue: tap “+ Queue” on the spool page, or the printer icon in the spool list. The “All” button queues every spool shown on the screen.',
     'Pon las bobinas en la cola: toca “+ Cola” en la página de la bobina, o el icono de impresora en la lista. El botón “Todas” añade a la cola todas las bobinas que aparecen en la pantalla.'),
    ('No menu, toque em “Fila de Etiquetas” (só aparece quando há algo na fila).',
     'Open “Label Queue” in the menu (it only appears when something is queued).',
     'En el menú, toca “Cola de Etiquetas” (solo aparece si hay algo en la cola).'),
    ('Toque em “Imprimir PDF”. Depois de imprimir, toque em “Limpar Fila”.',
     'Tap “Print PDF”. Once the labels are printed, tap “Clear Queue”.',
     'Toca “Imprimir PDF”. Cuando hayas imprimido, toca “Vaciar Cola”.'),
    ('Como imprimo direto na impressora Niimbot?',
     'How do I print directly to a Niimbot printer?',
     '¿Cómo imprimo directamente en una impresora Niimbot?'),
    ('Niimbot é uma marca de impressora pequena de etiquetas, que se liga ao aparelho sem fio, por Bluetooth.',
     'Niimbot is a brand of small label printers that connect wirelessly to your device over Bluetooth.',
     'Niimbot es una marca de impresoras de etiquetas pequeñas que se conectan al dispositivo sin cables, por Bluetooth.'),
    ('Ligue a impressora e o Bluetooth do aparelho.',
     'Turn on the printer and your device’s Bluetooth.',
     'Enciende la impresora y el Bluetooth del dispositivo.'),
    ('Use o navegador Chrome ou Edge, com o endereço começando por https:// (conexão protegida). Safari e Firefox não imprimem direto. No iPhone, use a etiqueta em PDF.',
     'Use Chrome or Edge, with an address that starts with https:// (a secure connection). Safari and Firefox can’t print directly. On an iPhone, use the PDF label.',
     'Usa Chrome o Edge, con una dirección que empiece por https:// (conexión segura). Safari y Firefox no imprimen directamente. En iPhone, usa la etiqueta en PDF.'),
    ('Toque em “Imprimir Niimbot”, na página do rolo ou na fila, e escolha a impressora na janela que o navegador abrir.',
     'Tap “Print Niimbot” on the spool page or in the queue, then choose the printer in the window your browser opens.',
     'Toca “Imprimir Niimbot” en la página de la bobina o en la cola y elige la impresora en la ventana que abre el navegador.'),
    ('Impressoras aceitas: {printers}. Se não puder usar a Niimbot, use a etiqueta em PDF.',
     'Supported printers: {printers}. If you can’t use a Niimbot, print the PDF label.',
     'Impresoras compatibles: {printers}. Si no puedes usar una Niimbot, usa la etiqueta en PDF.'),
    ('Para que serve o quadradinho (QR) da etiqueta?',
     'What is the small square (QR code) on the label for?',
     '¿Para qué sirve el cuadradito (QR) de la etiqueta?'),
    ('Ele abre a página do rolo quando é lido. Toque no ícone de QR no alto da tela. Se a câmera não funcionar, digite o número do rolo no campo abaixo da imagem e toque em “Buscar”.',
     'Scanning it opens the spool’s page. Tap the QR icon at the top of the screen. If the camera doesn’t work, type the spool number in the field below the picture and tap “Search”.',
     'Al leerlo se abre la página de la bobina. Toca el icono de QR de arriba. Si la cámara no funciona, escribe el número de la bobina en el campo de debajo de la imagen y toca “Buscar”.'),
    ('Como vejo o que está acabando?',
     'How do I see what is running low?',
     '¿Cómo veo lo que se está acabando?'),
    ('Há duas listas no menu “Relatórios”, e elas respondem perguntas diferentes.',
     'The “Reports” menu has two lists, and each answers a different question.',
     'En el menú “Informes” hay dos listas, y cada una responde a una pregunta distinta.'),
    ('“Rolos perto do fim” olha cada rolo sozinho. Um rolo aparece se tiver menos que o limite em gramas OU menos que o limite em porcentagem: basta um dos dois.',
     '“Spools running low” looks at each spool separately. A spool is listed if it is under the limit in grams OR under the percentage limit: either one is enough.',
     '“Bobinas por agotarse” mira cada bobina por separado. Una bobina aparece si está por debajo del límite en gramos O del límite en porcentaje: basta con uno.'),
    ('“Estoque Baixo” soma todos os rolos ativos do mesmo filamento. Exemplo: com o limite em 1.000 g, dois rolos de 400 g somam 800 g e o filamento aparece.',
     '“Low Stock” adds up all active spools of the same filament. Example: with a limit of 1000 g, two 400 g spools add up to 800 g, so the filament is listed.',
     '“Stock Bajo” suma todas las bobinas activas del mismo filamento. Ejemplo: con un límite de 1000 g, dos bobinas de 400 g suman 800 g y el filamento aparece.'),
    ('Um filamento sem nenhum rolo ativo não aparece nessas listas. Os limites são definidos pelo administrador.',
     'A filament with no active spools does not appear in either list. The administrator sets the limits.',
     'Un filamento sin bobinas activas no aparece en estas listas. Los límites los define el administrador.'),
    ('O rolo acabou. O que eu faço?',
     'I used up a spool. What do I do?',
     'Se me acabó una bobina. ¿Qué hago?'),
    ('Na página do rolo, toque em “Finalizar rolo” e depois em “Sim, finalizar”. O mesmo botão aparece no leitor de QR.',
     'On the spool page, tap “Finish spool”, then “Yes, finish”. The same button is in the QR scanner.',
     'En la página de la bobina, toca “Finalizar bobina” y después “Sí, finalizar”. El mismo botón está en el lector de QR.'),
    ('O rolo sai da lista de ativos, o histórico é guardado e ele passa a aparecer em “Ver finalizados”. Não há botão na tela para desfazer.',
     'The spool leaves the active list, keeps its history and moves to “View finished”. There is no on-screen button to undo this.',
     'La bobina sale de la lista de activas, conserva su historial y pasa a “Ver finalizadas”. No hay ningún botón en pantalla para deshacerlo.'),
    ('Finalizar e excluir são a mesma coisa?',
     'Is finishing a spool the same as deleting it?',
     '¿Finalizar y eliminar son lo mismo?'),
    ('Não. Finalizar guarda o histórico do rolo. Excluir apaga o rolo e todas as pesagens dele para sempre. Só o administrador exclui, pelo ícone de lixeira na lista de rolos.',
     'No. Finishing keeps the spool’s history. Deleting erases the spool and all of its weighings for good. Only an administrator can delete, using the trash icon in the spool list.',
     'No. Finalizar conserva el historial de la bobina. Eliminar borra para siempre la bobina y todos sus pesajes. Solo un administrador puede eliminar, con el icono de papelera de la lista de bobinas.'),
    ('Que relatórios existem?',
     'Which reports are there?',
     '¿Qué informes hay?'),
    ('Todos ficam no menu “Relatórios”.',
     'They are all in the “Reports” menu.',
     'Todos están en el menú “Informes”.'),
    ('“Inventário”: tudo o que há em estoque.',
     '“Inventory”: everything in stock.',
     '“Inventario”: todo lo que hay en stock.'),
    ('“Estatísticas”: contagem de marcas, materiais e cores.',
     '“Statistics”: how many brands, materials and colors you have.',
     '“Estadísticas”: recuento de marcas, materiales y colores.'),
    ('“Por Material” e “Por Local”: quanto há de cada tipo e em cada lugar.',
     '“By Material” and “By Location”: how much you have of each material and in each place.',
     '“Por Material” y “Por Ubicación”: cuánto tienes de cada material y en cada lugar.'),
    ('“Histórico de Peso”: as pesagens feitas.',
     '“Weight History”: every weighing recorded.',
     '“Historial de Peso”: todos los pesajes registrados.'),
    ('“Histórico de Consumo”: quanto foi gasto em cada mês.',
     '“Consumption History”: how much you used each month.',
     '“Historial de Consumo”: cuánto gastaste cada mes.'),
    ('O sistema pode me avisar no celular?',
     'Can the app send notifications to my phone?',
     '¿El sistema puede enviarme avisos al teléfono?'),
    ('Toque no seu nome, no alto da tela, e em “Notificações”.',
     'Tap your name at the top of the screen, then “Notifications”.',
     'Toca tu nombre, arriba en la pantalla, y luego “Notificaciones”.'),
    ('Toque em “Ativar notificações” e permita quando o aparelho perguntar.',
     'Tap “Enable notifications” and allow them when your device asks.',
     'Toca “Activar notificaciones” y acéptalas cuando el dispositivo lo pida.'),
    ('Em “Avisos”, ligue os que quiser e toque em “Salvar”.',
     'Under “Alerts”, turn on the ones you want and tap “Save”.',
     'En “Avisos”, activa los que quieras y toca “Guardar”.'),
    ('No iPhone (iOS 16.4 ou mais novo), antes disso abra o sistema no Safari, toque em Compartilhar, depois em “Adicionar à Tela de Início”, e abra pelo ícone novo.',
     'On an iPhone (iOS 16.4 or later), first open the app in Safari, tap Share, then “Add to Home Screen”, and open it from the new icon.',
     'En un iPhone (iOS 16.4 o posterior), primero abre el sistema en Safari, toca Compartir y luego “Añadir a pantalla de inicio” (o “Agregar a Inicio”), y ábrelo desde el nuevo icono.'),
    ('A câmera não abre. O que eu faço?',
     'The camera won’t open. What do I do?',
     'La cámara no se abre. ¿Qué hago?'),
    ('O endereço precisa começar com https:// (conexão protegida).',
     'The address must start with https:// (a secure connection).',
     'La dirección debe empezar por https:// (conexión segura).'),
    ('Permita o uso da câmera quando o aparelho perguntar. Se você negou, libere nas configurações do navegador.',
     'Allow camera access when your device asks. If you blocked it, allow it in your browser settings.',
     'Permite usar la cámara cuando el dispositivo lo pida. Si la bloqueaste, actívala en los ajustes del navegador.'),
    ('Para testar, toque no seu nome, “Notificações” e, em “Permissões do celular”, toque em “Testar” ao lado de “Câmera”.',
     'To test it, tap your name, then “Notifications” and, under “Phone permissions”, tap “Test” next to “Camera”.',
     'Para probarla, toca tu nombre, “Notificaciones” y, en “Permisos del teléfono”, toca “Probar” junto a “Cámara”.'),
    ('Enquanto isso, digite o número do rolo no leitor e toque em “Buscar”.',
     'In the meantime, type the spool number in the scanner and tap “Search”.',
     'Mientras tanto, escribe el número de la bobina en el lector y toca “Buscar”.'),
    ('O QR da etiqueta não abre no meu celular',
     'The QR code on the label doesn’t open on my phone',
     'El QR de la etiqueta no se abre en mi teléfono'),
    ('O QR leva para o endereço que o administrador cadastrou em “Configurações”. Se ele estiver errado, ou se o celular não alcançar esse endereço, a página não abre. Peça ao administrador para corrigir e imprima a etiqueta de novo.',
     'The QR code points to the address the administrator entered in “Settings”. If that address is wrong, or your phone can’t reach it, the page won’t open. Ask the administrator to fix it, then print the label again.',
     'El QR lleva a la dirección que el administrador puso en “Ajustes”. Si está mal, o tu teléfono no puede acceder a ella, la página no se abre. Pide al administrador que la corrija y vuelve a imprimir la etiqueta.'),
    ('A impressora Niimbot não conecta',
     'The Niimbot printer won’t connect',
     'La impresora Niimbot no se conecta'),
    ('Confira se a impressora está ligada e perto, se o Bluetooth está ligado, se o navegador é Chrome ou Edge e se o endereço começa com https://.',
     'Check that the printer is on and close by, Bluetooth is on, you are using Chrome or Edge, and the address starts with https://.',
     'Comprueba que la impresora esté encendida y cerca, que el Bluetooth esté activado, que uses Chrome o Edge y que la dirección empiece por https://.'),
    ('A mensagem “Impressora não reconhecida” quer dizer que esse modelo não é aceito. Use a etiqueta em PDF.',
     'The message “Unrecognized printer” means that model isn’t supported. Print the PDF label instead.',
     'El mensaje “Impresora no reconocida” significa que ese modelo no es compatible. Usa la etiqueta en PDF.'),
    ('Como troco minha senha?',
     'How do I change my password?',
     '¿Cómo cambio mi contraseña?'),
    ('Toque no seu nome, no alto da tela, e em “Trocar senha”.',
     'Tap your name at the top of the screen, then “Change password”.',
     'Toca tu nombre, arriba en la pantalla, y luego “Cambiar contraseña”.'),
    ('O que é a verificação em duas etapas? E se eu perder o celular?',
     'What is two-factor authentication? What if I lose my phone?',
     '¿Qué es la verificación en dos pasos? ¿Y si pierdo el teléfono?'),
    ('É um código extra pedido no login, além da senha (também chamado de 2FA). Ele vem de um aplicativo autenticador no celular (um app gratuito, como o Google Authenticator). Para ligar, toque no seu nome e em “Verificação em duas etapas”.',
     'An extra code you enter when signing in, on top of your password (also called 2FA). It comes from an authenticator app on your phone (a free app, such as Google Authenticator). To turn it on, tap your name, then “Two-factor authentication”.',
     'Es un código extra que escribes al iniciar sesión, además de la contraseña (también llamado 2FA). Lo genera una aplicación de autenticación en el teléfono (una aplicación gratuita, como Google Authenticator). Para activarlo, toca tu nombre y luego “Verificación en dos pasos”.'),
    ('Ao ligar, guarde os códigos de recuperação. Se perder o celular, digite um deles no lugar do código. Sem nenhum deles, peça ajuda a quem instalou o sistema.',
     'When you turn it on, save the recovery codes. If you lose your phone, enter one of them instead of the code. If you have none left, ask whoever installed the system for help.',
     'Al activarlo, guarda los códigos de recuperación. Si pierdes el teléfono, escribe uno de ellos en lugar del código. Si no tienes ninguno, pide ayuda a quien instaló el sistema.'),
    ('Outra pessoa pode só olhar, sem mexer?',
     'Can someone else look without changing anything?',
     '¿Puede otra persona mirar sin cambiar nada?'),
    ('No menu “Admin”, toque em “Usuários”.',
     'In the “Admin” menu, tap “Users”.',
     'En el menú “Admin”, toca “Usuarios”.'),
    ('Em “Novo Usuário”, informe o nome e a senha.',
     'Under “New User”, enter a username and password.',
     'En “Nuevo Usuario”, escribe el nombre y la contraseña.'),
    ('Em “Perfil”, escolha “Somente leitura” e toque em “Criar Usuário”.',
     'Under “Role”, choose “Read only” and tap “Create User”.',
     'En “Perfil”, elige “Solo lectura” y toca “Crear Usuario”.'),
    ('“Somente leitura” consulta e imprime etiquetas. “Administrador” faz tudo. No primeiro acesso, o sistema pede que a pessoa troque a senha.',
     '“Read only” can look things up and print labels. “Administrator” can do everything. The first time the person signs in, the app asks them to change the password.',
     '“Solo lectura” puede consultar e imprimir etiquetas. “Administrador” puede hacerlo todo. La primera vez que la persona entra, el sistema le pide que cambie la contraseña.'),
    ('O que dá para ajustar em Configurações?',
     'What can I change in Settings?',
     '¿Qué puedo ajustar en Ajustes?'),
    ('No menu “Admin” → “Configurações”: o endereço do sistema (usado no QR das etiquetas), a moeda, os limites que avisam estoque baixo, o tamanho da etiqueta e a impressão Niimbot. Ao terminar, toque em “Salvar Configurações”.',
     'In “Admin” → “Settings”: the system address (used in the label QR codes), the currency, the low stock limits, the label size and Niimbot printing. When you’re done, tap “Save Settings”.',
     'En “Admin” → “Ajustes”: la dirección del sistema (la que va en el QR de las etiquetas), la moneda, los límites de stock bajo, el tamaño de la etiqueta y la impresión Niimbot. Al terminar, toca “Guardar Ajustes”.'),
    ('Como guardo uma cópia de segurança?',
     'How do I back up my data?',
     '¿Cómo hago una copia de seguridad?'),
    ('Backup é uma cópia de tudo, para o caso de o computador do sistema estragar. No menu “Admin” → “Backup”, toque em “Baixar backup” e guarde o arquivo em outro lugar.',
     'A backup is a spare copy of everything, in case the computer running the system breaks. In “Admin” → “Backup”, tap “Download backup” and keep the file somewhere else.',
     'Una copia de seguridad guarda todo, por si se daña el equipo donde está el sistema. En “Admin” → “Copia de seguridad”, toca “Descargar copia” y guarda el archivo en otro lugar.'),
    ('O sistema também faz uma cópia por dia e guarda uma para cada dia da semana (no máximo 7): a nova substitui a do mesmo dia da semana anterior. “Restaurar backup” troca TODOS os dados atuais, inclusive usuários e senhas, pelos do arquivo.',
     'The system also makes a backup every day and keeps one for each day of the week (up to 7): each new one replaces the one from the same weekday the week before. “Restore backup” replaces ALL current data, including users and passwords, with what is in the file.',
     'El sistema además hace una copia cada día y conserva una por cada día de la semana (7 como máximo): la nueva sustituye a la del mismo día de la semana anterior. “Restaurar copia” reemplaza TODOS los datos actuales, incluidos usuarios y contraseñas, por los del archivo.'),
    ('Como atualizo o sistema?',
     'How do I update the system?',
     '¿Cómo actualizo el sistema?'),
    ('No menu “Admin” → “Atualizações”. Quando houver versão nova, toque em “Atualizar agora” e espere: o sistema reinicia em 1 ou 2 minutos.',
     'Go to “Admin” → “Updates”. When a new version is available, tap “Update now” and wait: the system restarts in 1 or 2 minutes.',
     'En “Admin” → “Actualizaciones”, cuando haya una versión nueva, toca “Actualizar ahora” y espera: el sistema se reinicia en 1 o 2 minutos.'),
    ('Como ligo uma balança ou o Home Assistant?',
     'How do I connect a scale or Home Assistant?',
     '¿Cómo conecto una balanza o Home Assistant?'),
    ('No menu “Admin” → “Integrações”. Cada aparelho ou programa usa uma chave de API, que é uma senha longa. O Home Assistant (programa de automação da casa) só consulta. O SpoolmanScale (uma balança que envia o peso sozinha) também altera dados.',
     'Go to “Admin” → “Integrations”. Each device or program uses an API key, which is a long password. Home Assistant (a home automation program) can only read data. SpoolmanScale (a scale that sends the weight by itself) can also change it.',
     'En “Admin” → “Integraciones”. Cada aparato o programa usa una clave de API, que es una contraseña larga. Home Assistant (un programa de automatización del hogar) solo puede consultar. SpoolmanScale (una balanza que envía el peso sola) también puede modificar datos.'),
    ('O fio de plástico usado pela impressora 3D. No sistema, é o produto: tipo, marca, linha e cor.',
     'The plastic strand a 3D printer melts to print. In the app it is the product: material, brand, product line and color.',
     'El hilo de plástico que la impresora 3D funde para imprimir. En el sistema es el producto: material, marca, línea y color.'),
    ('Rolo',
     'Spool',
     'Bobina'),
    ('Cada unidade de filamento que você tem, com o seu código (SP-0001).',
     'Each roll of filament you own, with its own code (SP-0001).',
     'Cada rollo de filamento que tienes, con su código (SP-0001).'),
    ('A roda vazia em que o fio vem enrolado.',
     'The bare reel the filament comes wound on.',
     'El soporte donde viene enrollado el filamento.'),
    ('Tara',
     'Tare',
     'Tara'),
    ('O peso do carretel vazio. Exemplo: 180 g.',
     'The weight of the empty spool. Example: 180 g.',
     'El peso del carrete vacío. Ejemplo: 180 g.'),
    ('Peso bruto',
     'Gross weight',
     'Peso bruto'),
    ('O número da balança com o rolo inteiro: fio mais carretel.',
     'What the scale shows with the whole spool on it: filament plus reel.',
     'Lo que marca la balanza con la bobina entera: filamento más carrete.'),
    ('Filamento (g) ou Peso Atual',
     'Filament (g) or Current Weight',
     'Filamento (g) o Peso Actual'),
    ('Quanto de fio resta: peso bruto menos a tara.',
     'How much filament is left: gross weight minus tare.',
     'Cuánto filamento queda: peso bruto menos tara.'),
    ('Peso da embalagem',
     'Filament weight when new',
     'Peso inicial de filamento'),
    ('Quanto filamento a caixa diz ter, sem o carretel. Exemplo: 1.000 g num rolo de 1 kg.',
     'The amount of filament stated on the box, not counting the reel. Example: 1000 g for a 1 kg spool.',
     'La cantidad de filamento que indica la caja, sin contar el carrete. Ejemplo: 1000 g en una bobina de 1 kg.'),
    ('Rolo que você marcou como acabado. O histórico fica guardado.',
     'A spool you marked as used up. Its history is kept.',
     'Una bobina que marcaste como terminada. Se conserva su historial.'),
    ('Fila de etiquetas',
     'Label queue',
     'Cola de etiquetas'),
    ('A lista de rolos esperando para ter a etiqueta impressa.',
     'The list of spools waiting for their labels to be printed.',
     'La lista de bobinas pendientes de imprimir su etiqueta.'),
    ('Limite',
     'Limit',
     'Límite'),
    ('O ponto que dispara o aviso de que está acabando.',
     'The point below which you are warned that something is running low.',
     'El punto por debajo del cual se avisa de que algo se está acabando.'),
    ('QR code',
     'QR code',
     'Código QR'),
    ('O quadradinho cheio de pontos que a câmera do celular lê.',
     'The small square full of dots that a phone camera can read.',
     'El cuadradito lleno de puntos que la cámara del teléfono puede leer.'),
    ('Hex',
     'Hex',
     'Hex'),
    ('Um código que representa uma cor na tela. Exemplo: #000000 é preto.',
     'A code that stands for a color on screen. Example: #000000 is black.',
     'Un código que representa un color en pantalla. Ejemplo: #000000 es negro.'),
    ('URL (endereço)',
     'URL (address)',
     'URL (dirección)'),
    ('O endereço que se digita no navegador para abrir o sistema.',
     'The address you type in the browser to open the system.',
     'La dirección que escribes en el navegador para abrir el sistema.'),
    ('HTTPS',
     'HTTPS',
     'HTTPS'),
    ('Conexão protegida: o endereço começa com https://.',
     'A secure connection: the address starts with https://.',
     'Una conexión segura: la dirección empieza por https://.'),
    ('Uma senha longa para outro aparelho ou programa usar o sistema.',
     'A long password that lets another device or program use the system.',
     'Una contraseña larga para que otro aparato o programa use el sistema.'),
    ('Uma cópia de segurança de todos os dados.',
     'A spare copy of all your data.',
     'Una copia de todos tus datos, guardada por si algo falla.'),
    ('2FA (verificação em duas etapas)',
     '2FA (two-factor authentication)',
     '2FA (verificación en dos pasos)'),
    ('Um código extra pedido no login, além da senha.',
     'An extra code you enter when signing in, on top of your password.',
     'Un código extra que escribes al iniciar sesión, además de la contraseña.'),
    ('Saiba mais',
     'Learn more',
     'Más información'),
    ('Ajuda sobre {campo}',
     'Help: {campo}',
     'Ayuda sobre {campo}'),
    ('Abrir a ajuda desta tela',
     'Open help for this screen',
     'Abrir la ayuda de esta pantalla'),
    ('de {n}g da embalagem',
     'of {n} g when new',
     'de {n} g iniciales'),
    ('Este rolo não tem o peso do carretel vazio cadastrado: o plástico do carretel vai ser contado como filamento. Dá para salvar assim mesmo.',
     'No empty spool weight is set for this spool, so the plastic of the reel will be counted as filament. You can still save.',
     'Esta bobina no tiene el peso del carrete vacío, así que el plástico del carrete se contará como filamento. Puedes guardar de todos modos.'),
    ('Peso bruto é o número que a balança mostra com o rolo inteiro em cima: filamento mais carretel. O sistema desconta o carretel sozinho. Exemplo: a balança marca 1182 g e o carretel pesa 250 g, então restam 932 g de filamento.',
     'Gross weight is what the scale shows with the whole spool on it: filament plus reel. The app subtracts the empty spool for you. Example: the scale reads 1182 g and the empty spool weighs 250 g, so 932 g of filament are left.',
     'El peso bruto es lo que marca la balanza con la bobina entera encima: filamento más carrete. El sistema resta el carrete automáticamente. Ejemplo: la balanza marca 1182 g y el carrete pesa 250 g, así que quedan 932 g de filamento.'),
    ('Avisa você quando uma pesagem deixar um rolo com menos filamento que este peso, em gramas. É um limite seu, separado do que está nas Configurações. Exemplo: com 200, um rolo que ficou com 150 g gera um aviso.',
     'Notifies you when a weighing leaves a spool with less filament than this, in grams. This limit is yours alone, separate from the one in Settings. Example: with 200, a spool left with 150 g sends you a notification.',
     'Te avisa cuando un pesaje deja una bobina con menos filamento que este peso, en gramos. Es un límite tuyo, distinto del de Ajustes. Ejemplo: con 200, una bobina que se queda en 150 g genera un aviso.'),
    ('Avisa quando há rolos em uso sem pesar há mais que este número de dias. Exemplo: com 7, um rolo pesado há 10 dias gera o lembrete. Vem no máximo um lembrete a cada período (com 7, um a cada 7 dias), entre 9h e 21h.',
     'Reminds you when spools in use have not been weighed for more than this many days. Example: with 7, a spool last weighed 10 days ago triggers a reminder. You get at most one reminder per period (with 7, one every 7 days), between 9 am and 9 pm.',
     'Te avisa cuando hay bobinas en uso que llevan más de estos días sin pesarse. Ejemplo: con 7, una bobina pesada hace 10 días genera el recordatorio. Recibes como máximo un recordatorio por periodo (con 7, uno cada 7 días), entre las 9 y las 21 h.'),
    ('Uma chave de API é uma senha longa para outro aparelho, como uma balança, conversar com este sistema. Esta permite ler e também alterar dados, como registrar pesagens. Gerar nova chave faz a antiga parar de funcionar.',
     'An API key is a long password that lets another device, such as a scale, talk to this system. This one can read data and also change it, for example by recording weighings. Generating a new key stops the old one from working.',
     'Una clave de API es una contraseña larga para que otro aparato, como una balanza, se comunique con este sistema. Esta permite consultar y también modificar datos, por ejemplo registrar pesajes. Si generas una clave nueva, la anterior deja de funcionar.'),
    ('Uma chave de API é uma senha longa para outro programa, como o Home Assistant, conversar com este sistema. Esta só permite consultar, sem mudar nada. Gerar nova chave faz a antiga parar de funcionar.',
     'An API key is a long password that lets another program, such as Home Assistant, talk to this system. This one can only read; it changes nothing. Generating a new key stops the old one from working.',
     'Una clave de API es una contraseña larga para que otro programa, como Home Assistant, se comunique con este sistema. Esta solo permite consultar, sin cambiar nada. Si generas una clave nueva, la anterior deja de funcionar.'),
    ('É o endereço que você digita no navegador para abrir este sistema (também chamado de URL). Ele vai dentro do QR das etiquetas, o quadradinho que a câmera lê, e precisa abrir no celular. Exemplo: https://spool.exemplo.com.br.',
     'The address you type into your browser to open this system (also called the URL). It goes into the QR code on the labels, the small square the camera reads, so your phone must be able to open it. Example: https://spool.example.com.',
     'Es la dirección que escribes en el navegador para abrir este sistema (también llamada URL). Va dentro del QR de las etiquetas, el cuadradito que lee la cámara, así que tu teléfono tiene que poder abrirla. Ejemplo: https://spool.example.com.'),
    ('Soma o que resta em todos os rolos ativos do mesmo filamento. Se a soma for menor que este número, o filamento aparece em Estoque Baixo. Exemplo: com 1000, dois rolos com 400 g cada somam 800 g e aparecem.',
     'Adds up what is left on all active spools of the same filament. If the total is below this number, the filament is listed under Low Stock. Example: with 1000, two spools holding 400 g each add up to 800 g, so they are listed.',
     'Suma lo que queda en todas las bobinas activas del mismo filamento. Si el total es menor que este número, el filamento aparece en Stock Bajo. Ejemplo: con 1000, dos bobinas con 400 g cada una suman 800 g y aparecen.'),
    ('Basta atingir um dos dois limites para o rolo aparecer.',
     'A spool is listed as soon as it reaches either limit.',
     'Basta con alcanzar uno de los dos límites para que la bobina aparezca.'),
    ('Limite (g)',
     'Limit (g)',
     'Límite (g)'),
    ('É o ponto que dispara o aviso. O rolo aparece em Rolos perto do fim com menos gramas que isto OU menos que a porcentagem ao lado: basta um dos dois. Exemplo: 200.',
     'The point at which you are warned. A spool is listed under Spools running low when it has fewer grams than this OR less than the percentage next to it: either one is enough. Example: 200.',
     'El punto a partir del cual se avisa. La bobina aparece en Bobinas por agotarse si tiene menos gramos que este número O menos que el porcentaje de al lado: basta con uno. Ejemplo: 200.'),
    ('Limite (%)',
     'Limit (%)',
     'Límite (%)'),
    ('O mesmo limite, em porcentagem do peso da embalagem. Basta um dos dois. Exemplo: com 200 g e 20%, um rolo de 3 kg com 500 g aparece pela porcentagem.',
     'The same limit as a percentage of the filament weight when new. Either one is enough. Example: with 200 g and 20%, a 3 kg spool with 500 g left is listed because of the percentage.',
     'El mismo límite, como porcentaje del peso inicial de filamento. Basta con uno. Ejemplo: con 200 g y 20%, una bobina de 3 kg a la que le quedan 500 g aparece por el porcentaje.'),
    ('Medida da etiqueta de um lado ao outro, no arquivo PDF. Meça a sua etiqueta com uma régua. Exemplo: 60 mm.',
     'The label’s width, side to side, in the PDF file. Measure your label with a ruler. Example: 60 mm.',
     'El ancho de la etiqueta, de lado a lado, en el archivo PDF. Mide tu etiqueta con una regla. Ejemplo: 60 mm.'),
    ('Medida da etiqueta de cima a baixo, no arquivo PDF. Exemplo: 40 mm.',
     'The label’s height, top to bottom, in the PDF file. Example: 40 mm.',
     'El alto de la etiqueta, de arriba abajo, en el archivo PDF. Ejemplo: 40 mm.'),
    ('Não é preciso escolher: o sistema reconhece a impressora Niimbot quando conecta e recusa modelo que não conhece. Modelos aceitos:',
     'There is nothing to choose: the app identifies the Niimbot printer when it connects and refuses models it does not know. Supported models:',
     'No hace falta elegir: el sistema reconoce la impresora Niimbot al conectarse y rechaza los modelos que no conoce. Modelos compatibles:'),
    ('Somente leitura só consulta: vê o estoque e os relatórios, imprime etiquetas e usa a fila, mas não cadastra, não edita e não pesa. Administrador faz tudo: cadastra, pesa, finaliza, exclui e configura.',
     'Read only can look but not change: it sees stock and reports, prints labels and uses the queue, but cannot add, edit or weigh. Administrator can do everything: add, weigh, finish, delete and configure.',
     'Solo lectura puede mirar pero no cambiar: ve el stock y los informes, imprime etiquetas y usa la cola, pero no registra, edita ni pesa. Administrador puede hacerlo todo: registrar, pesar, finalizar, eliminar y configurar.'),
    ('Somente leitura',
     'Read only',
     'Solo lectura'),
    ('Administrador',
     'Administrator',
     'Administrador'),
    ('Carretéis vazios',
     'Empty spools',
     'Carretes vacíos'),
    ('Filamento (g)',
     'Filament (g)',
     'Filamento (g)'),
    ('Peso da embalagem (g)',
     'Filament weight when new (g)',
     'Peso inicial de filamento (g)'),
    ('É a linha do produto dentro da marca, como vem escrito na caixa. Exemplo: Basic, Matte (fosco), Silk (brilhante).',
     'The product line within the brand, as printed on the box. Examples: Basic, Matte, Silk (shiny).',
     'La línea de producto dentro de la marca, tal como aparece en la caja. Ejemplo: Basic, Matte (mate), Silk (brillante).'),
    ('Toque no quadradinho colorido e escolha a cor mais parecida: o código ao lado se preenche sozinho. Esse código se chama hex. Exemplo: #000000 é preto.',
     'Tap the small colored square and pick the closest color; the code next to it fills in automatically. That code is called hex. Example: #000000 is black.',
     'Toca el cuadradito de color y elige el más parecido: el código de al lado se rellena solo. Ese código se llama hex. Ejemplo: #000000 es negro.'),
    ('Marque se o filamento tem duas cores e escolha a segunda no campo que aparece. Se desmarcar e salvar, a segunda cor é apagada.',
     'Check this if the filament has two colors, then pick the second one in the field that appears. If you uncheck it and save, the second color is erased.',
     'Márcalo si el filamento tiene dos colores y elige el segundo en el campo que aparece. Si lo desmarcas y guardas, el segundo color se borra.'),
    ('Marque se dá para ver através do filamento. A etiqueta ganha a palavra Translúcido, a não ser que o nome da cor já diga isso.',
     'Check this if you can see through the filament. The label gets the word Translucent, unless the color name already says so.',
     'Márcalo si se puede ver a través del filamento. La etiqueta incluye la palabra Translúcido, salvo que el nombre del color ya lo diga.'),
    ('O nome do fabricante ou o que você preferir para esta cor. É ele que sai na etiqueta impressa. Exemplo: Azul Cobalto. Se ficar vazio, o sistema dá um nome a partir da cor escolhida.',
     'The maker’s name for this color, or any name you like. This is what gets printed on the label. Example: Cobalt Blue. If you leave it blank, the app names it from the color you picked.',
     'El nombre que le da el fabricante a este color, o el que prefieras. Es el que sale impreso en la etiqueta. Ejemplo: Azul Cobalto. Si lo dejas vacío, el sistema le pone un nombre según el color elegido.'),
    ('Total de filamento (g)',
     'Total filament (g)',
     'Filamento total (g)'),
    ('Total de filamento (kg)',
     'Total filament (kg)',
     'Filamento total (kg)'),
    ('Peso das embalagens (kg)',
     'Filament weight when new (kg)',
     'Peso inicial de filamento (kg)'),
    ('do peso da embalagem.',
     'of the weight when new.',
     'del peso inicial.'),
    ('Ajustar limite',
     'Adjust limit',
     'Ajustar límite'),
    ('Nenhum spool abaixo do limite configurado.',
     'No spools are below the limit.',
     'Ninguna bobina está por debajo del límite.'),
    ('Nenhum filamento abaixo do limite configurado.',
     'No filaments are below the limit.',
     'Ningún filamento está por debajo del límite.'),
    ('É quanto pesa o carretel sem nenhum filamento (a tara). Coloque um carretel já vazio na balança e anote o número. Exemplo: 250.',
     'What the spool weighs with no filament on it (the tare). Put an empty one on the scale and note the reading. Example: 250.',
     'Lo que pesa el carrete sin filamento (la tara). Pon un carrete ya vacío en la balanza y anota lo que marca. Ejemplo: 250.'),
    ('Carretel é a roda de plástico ou papelão onde o filamento vem enrolado. Escolha o seu na lista: o sistema desconta o peso dele em toda pesagem. Exemplo: um carretel que vazio pesa 250 g.',
     'The empty spool is the plastic or cardboard reel the filament is wound on. Select this if yours is in the list: the app subtracts its weight at every weighing. Example: a reel that weighs 250 g when empty.',
     'El carrete es el soporte de plástico o cartón en el que viene enrollado el filamento. Elige el tuyo en la lista: el sistema resta su peso en cada pesaje. Ejemplo: un carrete que vacío pesa 250 g.'),
    ('Não está na lista (digite o peso)',
     'Not listed (enter weight)',
     'No está en la lista (escribe el peso)'),
    ('Tara é o peso só do carretel vazio, em gramas. Preencha se o seu carretel não está na lista. Exemplo: pesou um vazio e deu 212, digite 212. Em branco, conta como 0 g, a não ser que uma balança ligada ao sistema já tenha informado esse peso.',
     'Tare is the weight of the empty spool alone, in grams. Fill this in if your spool is not on the list. Example: an empty one weighs 212 on your scale, so type 212. If left blank, it counts as 0 g, unless a scale connected to the system has already reported that weight.',
     'La tara es el peso del carrete vacío, en gramos. Rellénala si tu carrete no está en la lista. Ejemplo: pesas uno vacío y marca 212; escribe 212. Si la dejas en blanco, cuenta como 0 g, salvo que una balanza conectada al sistema ya haya informado ese peso.'),
    ('Sem o peso do carretel vazio, o plástico do carretel vai ser contado como filamento. Escolha um modelo ou digite o peso. Dá para salvar assim mesmo.',
     'Without the empty spool weight, the plastic of the reel will be counted as filament. Choose a model or enter the weight. You can still save.',
     'Sin el peso del carrete vacío, el plástico del carrete se contará como filamento. Elige un modelo o escribe el peso. Puedes guardar de todos modos.'),
    ('É quanto filamento a embalagem diz que o rolo tem, sem contar o carretel. Num rolo de 1 kg, escreva 1000. É a base da porcentagem que resta.',
     'How much filament the package says is on the spool, not counting the reel. For a 1 kg spool, type 1000. The remaining percentage is based on it.',
     'La cantidad de filamento que indica el envase, sin contar el carrete. Para una bobina de 1 kg, escribe 1000. El porcentaje restante se calcula sobre este número.'),
    ('Quantos rolos iguais cadastrar de uma vez, cada um com o seu próprio número. Exemplo: se comprou 3 rolos pretos iguais, escreva 3. O máximo é 50.',
     'How many identical spools to add at once; each gets its own number. Example: if you bought 3 identical black spools, type 3. The maximum is 50.',
     'Cuántas bobinas iguales registrar a la vez; cada una tendrá su propio número. Ejemplo: si compraste 3 bobinas negras iguales, escribe 3. El máximo es 50.'),
    ('Assuntos da ajuda',
     'Help topics',
     'Temas de ayuda'),
    ('Você está em',
     'You are here',
     'Estás aquí'),
    ('Veja também:',
     'See also:',
     'Consulta también:'),
    ('Assunto anterior',
     'Previous topic',
     'Tema anterior'),
    ('Próximo assunto',
     'Next topic',
     'Tema siguiente'),
)
for _pt, _en, _es in _HELP:
    _EN[_pt] = _en
    _ES[_pt] = _es


# Strings the pages used without a translation.
_EN['Limpar toda a fila de impressão?'] = 'Clear the whole print queue?'
_ES['Limpar toda a fila de impressão?'] = '¿Vaciar toda la cola de impresión?'
_EN['Adicionar'] = 'Add'
_ES['Adicionar'] = 'Agregar'
_EN['ex: Bambu Lab'] = 'e.g. Bambu Lab'
_ES['ex: Bambu Lab'] = 'p. ej., Bambu Lab'
_EN['e salvar localmente. Ou faça upload manual de um arquivo PNG/JPG/WEBP.'] = 'and save it locally. Or upload a PNG/JPG/WEBP file yourself.'
_ES['e salvar localmente. Ou faça upload manual de um arquivo PNG/JPG/WEBP.'] = 'y guardarlo localmente. O sube tú mismo un archivo PNG/JPG/WEBP.'


def get_translator(lang: str):
    table = _TABLES.get(lang, {})

    def _(s: str) -> str:
        return table.get(s, s)

    return _

# Inventário agrupado
_EN["Visualização"] = "View"
_EN["Cada rolo"] = "Each spool"
_EN["Agrupar por marca, material e cor"] = "Group by brand, material and color"
_EN["{g} grupos · {n} rolos"] = "{g} groups · {n} spools"
_ES["Visualização"] = "Vista"
_ES["Cada rolo"] = "Cada bobina"
_ES["Agrupar por marca, material e cor"] = "Agrupar por marca, material y color"
_ES["{g} grupos · {n} rolos"] = "{g} grupos · {n} bobinas"

# Inventario: visao por material, ordenacao, nome da cor
_EN["Agrupar por material e cor"] = "Group by material and color"
_EN["Ordenar por"] = "Sort by"
_EN["Ordenar: material e marca"] = "Sort: material and brand"
_EN["Ordenar: cor"] = "Sort: color"
_EN["Ordenar: menor estoque primeiro"] = "Sort: lowest stock first"
_EN["Ordenar: maior estoque primeiro"] = "Sort: highest stock first"
_EN["Resumo do estoque"] = "Stock summary"
_EN["Rolos"] = "Spools"
_EN["{n} rolos"] = "{n} spools"
_EN["Ordenar: mais rolos primeiro"] = "Sort: most spools first"
_EN["Ordenar: mais recentes primeiro"] = "Sort: newest first"
_ES["Agrupar por material e cor"] = "Agrupar por material y color"
_ES["Ordenar por"] = "Ordenar por"
_ES["Ordenar: material e marca"] = "Orden: material y marca"
_ES["Ordenar: cor"] = "Orden: color"
_ES["Ordenar: menor estoque primeiro"] = "Orden: menor stock primero"
_ES["Ordenar: maior estoque primeiro"] = "Orden: mayor stock primero"
_ES["Resumo do estoque"] = "Resumen del stock"
_ES["Rolos"] = "Bobinas"
_ES["{n} rolos"] = "{n} bobinas"
_ES["Ordenar: mais rolos primeiro"] = "Orden: más bobinas primero"
_ES["Ordenar: mais recentes primeiro"] = "Orden: más recientes primero"
_EN["Agrupar"] = "Group"
_ES["Agrupar"] = "Agrupar"
_EN["Qtd"] = "Qty"
_ES["Qtd"] = "Cant."
_EN["Mostrar rolos do grupo"] = "Show spools in this group"
_ES["Mostrar rolos do grupo"] = "Mostrar bobinas del grupo"
_EN['Rolos perto do fim'] = "Spools running low"
_ES['Rolos perto do fim'] = "Bobinas por agotarse"
_EN['Estoque baixo por filamento (g)'] = 'Low stock per filament (g)'
_ES['Estoque baixo por filamento (g)'] = 'Stock bajo por filamento (g)'
_EN['Critério: soma dos rolos ativos do filamento'] = "Criteria: total of the filament's active spools"
_ES['Critério: soma dos rolos ativos do filamento'] = 'Criterio: suma de las bobinas activas del filamento'
_EN['Escanear QR'] = 'Scan QR'
_ES['Escanear QR'] = 'Escanear QR'
_EN['QR não reconhecido'] = 'QR not recognized'
_ES['QR não reconhecido'] = 'QR no reconocido'
_EN['Este navegador não permite acessar a câmera (é preciso HTTPS).'] = 'This browser cannot access the camera (HTTPS is required).'
_ES['Este navegador não permite acessar a câmera (é preciso HTTPS).'] = 'Este navegador no permite acceder a la cámara (se requiere HTTPS).'
_EN['Acesso à câmera negado. Permita a câmera nas configurações do navegador ou digite o número do rolo abaixo.'] = 'Camera access denied. Allow the camera in your browser settings or type the spool number below.'
_ES['Acesso à câmera negado. Permita a câmera nas configurações do navegador ou digite o número do rolo abaixo.'] = 'Acceso a la cámara denegado. Permite la cámara en los ajustes del navegador o escribe el número de la bobina abajo.'
_EN['Não foi possível iniciar a câmera.'] = 'Could not start the camera.'
_ES['Não foi possível iniciar a câmera.'] = 'No se pudo iniciar la cámara.'
_EN['Não foi possível carregar o leitor de QR.'] = 'Could not load the QR reader.'
_ES['Não foi possível carregar o leitor de QR.'] = 'No se pudo cargar el lector de QR.'
_EN['Iniciando a câmera…'] = 'Starting the camera…'
_ES['Iniciando a câmera…'] = 'Iniciando la cámara…'
_EN['Aponte a câmera para o QR da etiqueta do rolo.'] = "Point the camera at the spool label's QR code."
_ES['Aponte a câmera para o QR da etiqueta do rolo.'] = 'Apunta la cámara al QR de la etiqueta de la bobina.'
_EN['Ao escanear, abrir:'] = 'When scanned, open:'
_ES['Ao escanear, abrir:'] = 'Al escanear, abrir:'
_EN['Pesagem'] = 'Weighing'
_ES['Pesagem'] = 'Pesaje'
_EN['Página do rolo'] = 'Spool page'
_ES['Página do rolo'] = 'Página de la bobina'
_EN['Nova versão disponível'] = 'New version available'
_ES['Nova versão disponível'] = 'Nueva versión disponible'
_EN['Recarregar'] = 'Reload'
_ES['Recarregar'] = 'Recargar'

# Scanner: resultado e pesagem dentro do modal (sem navegar)
_EN['Não foi possível carregar o rolo.'] = 'Could not load the spool.'
_ES['Não foi possível carregar o rolo.'] = 'No se pudo cargar la bobina.'
_EN['Rolo não encontrado.'] = 'Spool not found.'
_ES['Rolo não encontrado.'] = 'Bobina no encontrada.'
_EN['Não foi possível salvar a pesagem.'] = 'Could not save the weighing.'
_ES['Não foi possível salvar a pesagem.'] = 'No se pudo guardar el pesaje.'
_EN['Pesagem registrada.'] = 'Weighing recorded.'
_ES['Pesagem registrada.'] = 'Pesaje registrado.'
_EN['Ao escanear:'] = 'On scan:'
_ES['Ao escanear:'] = 'Al escanear:'
_EN['Ver o rolo'] = 'Show the spool'
_ES['Ver o rolo'] = 'Ver la bobina'
_EN['Número do rolo ou link da etiqueta'] = 'Spool number or label link'
_ES['Número do rolo ou link da etiqueta'] = 'Número de la bobina o enlace de la etiqueta'
_EN['Buscar'] = 'Search'
_ES['Buscar'] = 'Buscar'
_EN['Peso bruto (g)'] = 'Gross weight (g)'
_ES['Peso bruto (g)'] = 'Peso bruto (g)'
_EN['Salvar pesagem'] = "Save weight"
_ES['Salvar pesagem'] = 'Guardar pesaje'
_EN['Ler próximo'] = 'Scan next'
_ES['Ler próximo'] = 'Leer siguiente'
_EN['Abrir rolo'] = 'Open spool'
_ES['Abrir rolo'] = 'Abrir bobina'
_EN['não pesado'] = 'not weighed'
_ES['não pesado'] = 'sin pesar'
_EN['restante'] = 'remaining'
_ES['restante'] = 'restante'
_EN['Pesado em'] = 'Weighed on'
_ES['Pesado em'] = 'Pesado el'
_EN['Finalizado'] = 'Finished'
_ES['Finalizado'] = 'Finalizado'
_EN['Notificações'] = 'Notifications'
_ES['Notificações'] = 'Notificaciones'
_EN['Este aparelho'] = 'This device'
_ES['Este aparelho'] = 'Este dispositivo'
_EN['Ative para receber os avisos abaixo neste aparelho, mesmo com o app fechado.'] = 'Turn on to receive the alerts below on this device, even with the app closed.'
_ES['Ative para receber os avisos abaixo neste aparelho, mesmo com o app fechado.'] = 'Activa para recibir los avisos de abajo en este dispositivo, incluso con la app cerrada.'
_EN['Ativar notificações'] = 'Enable notifications'
_ES['Ativar notificações'] = 'Activar notificaciones'
_EN['Desativar neste aparelho'] = 'Disable on this device'
_ES['Desativar neste aparelho'] = 'Desactivar en este dispositivo'
_EN['Enviar teste'] = 'Send test'
_ES['Enviar teste'] = 'Enviar prueba'
_EN['No iPhone, as notificações só funcionam com o app adicionado à Tela de Início (iOS 16.4 ou mais novo).'] = 'On iPhone, notifications only work with the app added to the Home Screen (iOS 16.4 or newer).'
_ES['No iPhone, as notificações só funcionam com o app adicionado à Tela de Início (iOS 16.4 ou mais novo).'] = 'En iPhone, las notificaciones solo funcionan con la app añadida a la pantalla de inicio (iOS 16.4 o más reciente).'
_EN['Abra esta página no Safari.'] = 'Open this page in Safari.'
_ES['Abra esta página no Safari.'] = 'Abre esta página en Safari.'
_EN['Toque em Compartilhar e depois em “Adicionar à Tela de Início”.'] = 'Tap Share, then “Add to Home Screen”.'
_ES['Toque em Compartilhar e depois em “Adicionar à Tela de Início”.'] = 'Toca Compartir y luego “Añadir a pantalla de inicio”.'
_EN['Abra o Spool pelo ícone novo e volte aqui.'] = 'Open Spool from the new icon and come back here.'
_ES['Abra o Spool pelo ícone novo e volte aqui.'] = 'Abre Spool desde el icono nuevo y vuelve aquí.'
_EN['Aparelhos com notificações'] = 'Devices with notifications'
_ES['Aparelhos com notificações'] = 'Dispositivos con notificaciones'
_EN['desde'] = 'since'
_ES['desde'] = 'desde'
_EN['Nenhum aparelho inscrito ainda.'] = 'No device subscribed yet.'
_ES['Nenhum aparelho inscrito ainda.'] = 'Ningún dispositivo suscrito todavía.'
_EN['Avisos'] = 'Alerts'
_ES['Avisos'] = 'Avisos'
_EN['Rolo abaixo de'] = 'Spool below'
_ES['Rolo abaixo de'] = 'Bobina por debajo de'
_EN['Peso em gramas'] = 'Weight in grams'
_ES['Peso em gramas'] = 'Peso en gramos'
_EN['Quando sobrar só um rolo de um filamento'] = 'When only one spool of a filament is left'
_ES['Quando sobrar só um rolo de um filamento'] = 'Cuando solo quede una bobina de un filamento'
_EN['Lembrete de pesagem a cada'] = 'Weighing reminder every'
_ES['Lembrete de pesagem a cada'] = 'Recordatorio de pesaje cada'
_EN['Dias'] = 'Days'
_ES['Dias'] = 'Días'
_EN['dias'] = 'days'
_ES['dias'] = 'días'
_EN['Permissões do celular'] = 'Phone permissions'
_ES['Permissões do celular'] = "Permisos del teléfono"
_EN['Confira se este aparelho deixa o Spool usar a câmera (para escanear etiquetas) e enviar notificações.'] = 'Check that this device lets Spool use the camera (to scan labels) and send notifications.'
_ES['Confira se este aparelho deixa o Spool usar a câmera (para escanear etiquetas) e enviar notificações.'] = 'Comprueba que este dispositivo permite a Spool usar la cámara (para escanear etiquetas) y enviar notificaciones.'
_EN['Câmera'] = 'Camera'
_ES['Câmera'] = 'Cámara'
_EN['Testar'] = 'Test'
_ES['Testar'] = 'Probar'
_EN['Informe um peso entre {lo} e {hi} g.'] = 'Enter a weight between {lo} and {hi} g.'
_ES['Informe um peso entre {lo} e {hi} g.'] = 'Indica un peso entre {lo} y {hi} g.'
_EN['Informe um número de dias entre {lo} e {hi}.'] = 'Enter a number of days between {lo} and {hi}.'
_ES['Informe um número de dias entre {lo} e {hi}.'] = 'Indica un número de días entre {lo} y {hi}.'
_EN['Avisos salvos.'] = 'Alerts saved.'
_ES['Avisos salvos.'] = 'Avisos guardados.'
_EN['Aparelho removido.'] = 'Device removed.'
_ES['Aparelho removido.'] = 'Dispositivo quitado.'
_EN['Notificação de teste.'] = 'Test notification.'
_ES['Notificação de teste.'] = 'Notificación de prueba.'
_EN['computador'] = 'computer'
_ES['computador'] = 'ordenador'
_EN['Permitida'] = 'Allowed'
_ES['Permitida'] = 'Permitido'
_EN['Ainda não pedida'] = 'Not asked yet'
_ES['Ainda não pedida'] = 'Aún no solicitado'
_EN['Toque em Testar'] = 'Tap Test'
_ES['Toque em Testar'] = 'Toca Probar'
_EN['Sem informação neste aparelho'] = 'No information on this device'
_ES['Sem informação neste aparelho'] = 'Sin información en este dispositivo'
_EN['Câmera OK'] = 'Camera OK'
_ES['Câmera OK'] = 'Cámara OK'
_EN['Este navegador não dá acesso à câmera.'] = 'This browser cannot access the camera.'
_ES['Este navegador não dá acesso à câmera.'] = 'Este navegador no da acceso a la cámara.'
_EN['Este aparelho não tem câmera.'] = 'This device has no camera.'
_ES['Este aparelho não tem câmera.'] = 'Este dispositivo no tiene cámara.'
_EN['Não consegui abrir a câmera agora.'] = 'Could not open the camera right now.'
_ES['Não consegui abrir a câmera agora.'] = 'No pude abrir la cámara ahora.'
_EN['Notificações permitidas'] = 'Notifications allowed'
_ES['Notificações permitidas'] = 'Notificaciones permitidas'
_EN['Bloqueada. Para liberar:'] = 'Blocked. To allow:'
_ES['Bloqueada. Para liberar:'] = 'Bloqueado. Para permitir:'
_EN['toque no cadeado ao lado do endereço › Permissões › Permitir'] = 'tap the padlock next to the address › Permissions › Allow'
_ES['toque no cadeado ao lado do endereço › Permissões › Permitir'] = 'toca el candado junto a la dirección › Permisos › Permitir'
_EN['Ajustes › Safari › Câmera › Permitir'] = 'Settings › Safari › Camera › Allow'
_ES['Ajustes › Safari › Câmera › Permitir'] = 'Ajustes › Safari › Cámara › Permitir'
_EN['Ajustes › Safari › Notificações › Permitir'] = 'Settings › Safari › Notifications › Allow'
_ES['Ajustes › Safari › Notificações › Permitir'] = 'Ajustes › Safari › Notificaciones › Permitir'
_EN['Ajustes › Spool › Câmera › Permitir'] = 'Settings › Spool › Camera › Allow'
_ES['Ajustes › Spool › Câmera › Permitir'] = 'Ajustes › Spool › Cámara › Permitir'
_EN['Ajustes › Spool › Notificações › Permitir'] = 'Settings › Spool › Notifications › Allow'
_ES['Ajustes › Spool › Notificações › Permitir'] = 'Ajustes › Spool › Notificaciones › Permitir'
_EN['Este navegador não oferece notificações aqui.'] = 'This browser does not offer notifications here.'
_ES['Este navegador não oferece notificações aqui.'] = 'Este navegador no ofrece notificaciones aquí.'
_EN['No iPhone elas só funcionam no app instalado na Tela de Início.'] = 'On iPhone they only work in the app installed on the Home Screen.'
_ES['No iPhone elas só funcionam no app instalado na Tela de Início.'] = 'En iPhone solo funcionan en la app instalada en la pantalla de inicio.'
_EN['Este aparelho está inscrito.'] = 'This device is subscribed.'
_ES['Este aparelho está inscrito.'] = 'Este dispositivo está suscrito.'
_EN['Este aparelho ainda não está inscrito.'] = 'This device is not subscribed yet.'
_ES['Este aparelho ainda não está inscrito.'] = 'Este dispositivo aún no está suscrito.'
_EN['Pedindo permissão…'] = 'Asking for permission…'
_ES['Pedindo permissão…'] = 'Pidiendo permiso…'
_EN['A permissão não foi concedida.'] = 'Permission was not granted.'
_ES['A permissão não foi concedida.'] = 'No se concedió el permiso.'
_EN['Permissão negada.'] = 'Permission denied.'
_ES['Permissão negada.'] = 'Permiso denegado.'
_EN['Inscrito. Envie o teste para conferir.'] = 'Subscribed. Send the test to check.'
_ES['Inscrito. Envie o teste para conferir.'] = 'Suscrito. Envía la prueba para comprobar.'
_EN['O servidor recusou a inscrição.'] = 'The server refused the subscription.'
_ES['O servidor recusou a inscrição.'] = 'El servidor rechazó la suscripción.'
_EN['Não foi possível inscrever este aparelho.'] = 'Could not subscribe this device.'
_ES['Não foi possível inscrever este aparelho.'] = 'No se pudo suscribir este dispositivo.'
_EN['Notificações desativadas neste aparelho.'] = 'Notifications disabled on this device.'
_ES['Notificações desativadas neste aparelho.'] = 'Notificaciones desactivadas en este dispositivo.'
_EN['Não foi possível desativar.'] = 'Could not disable.'
_ES['Não foi possível desativar.'] = 'No se pudo desactivar.'
_EN['Enviando…'] = 'Sending…'
_ES['Enviando…'] = 'Enviando…'
_EN['Enviada: o serviço de push aceitou.'] = 'Sent: the push service accepted it.'
_ES['Enviada: o serviço de push aceitou.'] = 'Enviada: el servicio push la aceptó.'
_EN['Inscrição expirada e apagada: ative de novo.'] = 'Subscription expired and removed: enable again.'
_ES['Inscrição expirada e apagada: ative de novo.'] = 'Suscripción caducada y eliminada: actívala de nuevo.'
_EN['O serviço de push recusou.'] = 'The push service refused it.'
_ES['O serviço de push recusou.'] = 'El servicio push la rechazó.'
_EN['Não consegui enviar.'] = 'Could not send.'
_ES['Não consegui enviar.'] = 'No pude enviar.'
_EN['Este aparelho não está inscrito: ative as notificações primeiro.'] = 'This device is not subscribed: enable notifications first.'
_ES['Este aparelho não está inscrito: ative as notificações primeiro.'] = 'Este dispositivo no está suscrito: activa las notificaciones primero.'
_EN['Sem conexão: o teste não foi enviado.'] = 'No connection: the test was not sent.'
_ES['Sem conexão: o teste não foi enviado.'] = 'Sin conexión: la prueba no se envió.'
_EN['Não foi possível enviar o teste.'] = 'Could not send the test.'
_ES['Não foi possível enviar o teste.'] = 'No se pudo enviar la prueba.'

# ── Push notification triggers (notify.py) ──
_EN['Rolo acabando'] = 'Spool running out'
_ES['Rolo acabando'] = 'Rollo por acabarse'
_EN['{name} (SP-{id}): {g} g restantes'] = '{name} (SP-{id}): {g} g left'
_ES['{name} (SP-{id}): {g} g restantes'] = '{name} (SP-{id}): quedan {g} g'
_EN['Último rolo'] = 'Last spool'
_ES['Último rolo'] = 'Último rollo'
_EN['Só resta 1 rolo de {name}'] = 'Only 1 spool of {name} left'
_ES['Só resta 1 rolo de {name}'] = 'Solo queda 1 rollo de {name}'
_EN['Hora de pesar'] = 'Time to weigh'
_ES['Hora de pesar'] = 'Hora de pesar'
_EN['{n} rolos sem pesagem há mais de {days} dias'] = '{n} spools not weighed for more than {days} days'
_ES['{n} rolos sem pesagem há mais de {days} dias'] = '{n} rollos sin pesar hace más de {days} días'
_EN['1 rolo sem pesagem há mais de {days} dias'] = '1 spool not weighed for more than {days} days'
_ES['1 rolo sem pesagem há mais de {days} dias'] = '1 rollo sin pesar hace más de {days} días'

# ── Out-of-stock alert and last-spool banners ──
_EN['Acabou o filamento'] = 'Out of stock'
_ES['Acabou o filamento'] = 'Sin existencias'
_EN['Esse era o último rolo de {name}'] = 'That was the last spool of {name}'
_ES['Esse era o último rolo de {name}'] = 'Ese era el último rollo de {name}'
_EN['Esse era o último rolo de {name}. Sem estoque.'] = 'That was the last spool of {name}. Out of stock.'
_ES['Esse era o último rolo de {name}. Sem estoque.'] = 'Ese era el último rollo de {name}. Sin existencias.'
_EN['Só resta 1 rolo de {name}.'] = 'Only 1 spool of {name} left.'
_ES['Só resta 1 rolo de {name}.'] = 'Solo queda 1 rollo de {name}.'
_EN['Este é o último rolo de {name}.'] = 'This is the last spool of {name}.'
_ES['Este é o último rolo de {name}.'] = 'Este es el último rollo de {name}.'
_EN['Quando acabar o filamento (sem nenhum rolo)'] = 'When a filament runs out (no spool left)'
_ES['Quando acabar o filamento (sem nenhum rolo)'] = 'Cuando se acabe el filamento (sin ningún rollo)'

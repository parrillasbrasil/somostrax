# -*- coding: utf-8 -*-
"""Conteúdo do site SOMOSTRAX (consultoria de IA e operações).
Regra da casa: nada de cliente, caso, número de resultado, prêmio, preço ou tamanho de equipe inventado.
Para editar textos, mude as listas abaixo e rode `python3 build.py`."""

SITE = dict(
    name="SOMOSTRAX",
    url="https://www.somostrax.com.br",   # trocar pelo domínio real (também vale para sitemap, canonical e OG)
    desc="Consultoria de IA e operações para pequenas e médias empresas. Diagnóstico gratuito de 60 minutos, relatório escrito e um primeiro projeto funcionando em produção.",
    year="2026",
)

NAV = [
    ("solucoes.html", "Soluções"),
    ("metodo.html", "Como trabalhamos"),
    ("casos.html", "Casos"),
    ("sobre.html", "Sobre"),
]
CTA_LABEL = "Diagnóstico gratuito"
CTA_HREF = "diagnostico.html"

# ---------------------------------------------------------------- HERO (relatório de exemplo, ilustrativo)
HERO_DOC = dict(
    title="Mapa da operação",
    tag="Exemplo ilustrativo, não é um cliente",
    steps=[
        dict(t="Pedido chega no WhatsApp", pen=None, fix=None),
        dict(t="Alguém digita na planilha", pen="digitado de novo", fix="O agente lê o pedido e lança no sistema"),
        dict(t="Confirmação por telefone", pen="cliente espera", fix="Aviso de status automático, por mensagem"),
        dict(t="Nota e cobrança à mão", pen="esquecimentos", fix="Emissão e lembrete de cobrança automáticos"),
    ],
    legend=("Em vermelho, onde o tempo se perde.", "Em verde, o que muda."),
)

# ---------------------------------------------------------------- SINAIS (*frase* = marca-texto)
SIGNS = [
    "Os pedidos chegam por WhatsApp, e-mail e telefone, e *cada um anota de um jeito*.",
    "Para saber o resultado do mês, alguém precisa *juntar planilhas na mão*.",
    "Quando uma pessoa específica falta, *o processo trava*.",
    "O orçamento sai, e *ninguém lembra de retomar*.",
    "O cliente escreve à noite e *só recebe resposta no dia seguinte*.",
    "A informação existe, mas está em lugares que *não conversam entre si*.",
]

# ---------------------------------------------------------------- ESCADA DE OFERTAS (sequência real)
LADDER = [
    dict(slug="diagnostico", title="Diagnóstico gratuito", tag="Sem custo e sem compromisso",
         short="Uma conversa de 60 minutos sobre como a sua empresa funciona hoje.",
         long="Você conta como o trabalho acontece no dia a dia: de onde vêm os pedidos, quem faz o quê, onde as coisas travam. A gente pergunta, anota e devolve por escrito.",
         get=["Relatório com 3 ineficiências encontradas", "2 quick wins recomendados", "Avaliação de viabilidade: o que dá para fazer, o que não dá e o que falta saber"],
         time="Conversa de 60 minutos e relatório enviado depois"),
    dict(slug="mapa", title="Mapa da operação", tag="Escopo e valor combinados antes",
         short="O fluxo real, do pedido à cobrança, desenhado e priorizado.",
         long="Acompanhamos o trabalho como ele é, falando com quem faz. O resultado é um mapa simples de entender, com os pontos de atrito marcados e uma lista do que atacar primeiro.",
         get=["Mapa do fluxo atual, com os pontos de atrito", "Lista priorizada por ganho e esforço", "Escopo e valor do primeiro projeto, por escrito"],
         time="Depende do tamanho da operação; combinado na proposta"),
    dict(slug="quick-win", title="Quick win em produção", tag="O primeiro resultado de verdade",
         short="Uma automação ou um agente funcionando de ponta a ponta, escolhido por dar retorno rápido.",
         long="Em vez de um projeto grande e distante, entregamos uma coisa pequena que já roda na sua empresa. Ela mostra se a abordagem funciona e dá ao time confiança para o próximo passo.",
         get=["Uma solução funcionando na sua rotina", "Treinamento de quem vai usar", "Medição do antes e do depois"],
         time="Em torno de 30 a 45 dias, conforme o caso"),
    dict(slug="escala", title="Escala", tag="Quando o primeiro passo funcionou",
         short="Expandir o que deu certo e ligar as partes entre si.",
         long="Com o primeiro resultado medido, seguimos o roteiro priorizado: novas automações, painéis, integração entre sistemas e capacitação do time.",
         get=["Roteiro de evolução com etapas e escopos fechados", "Integração entre os sistemas da empresa", "Painéis para acompanhar o que mudou"],
         time="Em etapas, cada uma com escopo e valor próprios"),
    dict(slug="sob-medida", title="Solução sob medida", tag="Quando nada pronto resolve",
         short="Software próprio para o processo que faz sua empresa ser diferente.",
         long="Se o processo pede um sistema que não existe pronto, a MODTRAX desenvolve. O código e a documentação são entregues a você, para que a empresa nunca fique refém de fornecedor.",
         get=["Sistema desenvolvido para a sua operação", "Código-fonte e documentação entregues", "Manutenção e evolução combinadas por escrito"],
         time="Definido no escopo de cada projeto"),
]

# ---------------------------------------------------------------- FRENTES (as 8 soluções)
FRONTS = [
    dict(slug="automacao-de-processos", title="Automação de processos", art="flow",
         short="Tira da planilha e do “me manda no WhatsApp” o trabalho que se repete todo dia.",
         head="O trabalho repetido não precisa ser feito por gente.",
         lead="Muita empresa roda em planilhas, mensagens e na memória de quem está lá há mais tempo. Mapeamos a rotina real, escolhemos o que vale automatizar e conectamos os sistemas que você já usa.",
         signs=["A mesma informação é digitada em dois ou três lugares.", "Fechar o mês depende de alguém juntar planilhas na mão.",
                "Quando uma pessoa falta, o processo trava.", "Aprovações andam por mensagem e se perdem no caminho."],
         deliver=["Planilhas e rotinas manuais trocadas por fluxos automáticos", "Formulários, checklists e aprovações digitais",
                  "Integrações por API e webhooks entre os seus sistemas", "Conexão com ERP, CRM, e-mail e WhatsApp",
                  "Alertas e lembretes automáticos", "Documentação de cada fluxo, para você não depender de ninguém"],
         start="Um fluxo curto e repetitivo, como a entrada de pedidos ou um relatório semanal, funcionando de ponta a ponta.",
         related=["agentes-de-ia", "dados-e-paineis", "sistemas-sob-medida"],
         faq=[("Preciso trocar os sistemas que uso hoje?", "Em geral, não. Priorizamos conectar o que você já usa. Só propomos trocar quando o próprio sistema for o gargalo, e explicamos o motivo."),
              ("E se o meu processo estiver bagunçado?", "É o caso mais comum. O mapa da operação existe para ajustar o fluxo no papel antes de colocar qualquer ferramenta no meio.")]),
    dict(slug="agentes-de-ia", title="Agentes de IA", art="agent",
         short="Assistentes que leem e-mails, documentos e pedidos e fazem o trabalho de rotina, com uma pessoa revisando o que importa.",
         head="Quem lê e digita o dia inteiro merece um ajudante.",
         lead="Um agente de IA assume a leitura e a digitação que tomam o tempo do seu time: entende um pedido, confere com o cadastro, preenche o sistema e avisa quando algo não bate. As pessoas continuam decidindo.",
         signs=["Alguém passa horas lendo e-mails e PDFs para copiar dados.", "Pedidos, propostas e contratos chegam em formatos diferentes.",
                "A equipe faz sempre as mesmas perguntas a quem sabe a resposta.", "O conhecimento da empresa está na cabeça de poucas pessoas."],
         deliver=["Leitura e extração de dados de e-mails, PDFs e pedidos", "Assistente interno que responde com base nos documentos da empresa",
                  "Classificação e encaminhamento de solicitações", "Rascunhos de respostas, propostas e relatórios para revisão humana",
                  "Regras de aprovação: o agente propõe, a pessoa confirma", "Registro de tudo o que o agente fez"],
         start="Um agente cuidando de um único tipo de documento, com revisão humana em todas as saídas, até o time confiar no resultado.",
         related=["automacao-de-processos", "atendimento-inteligente", "treinamento-e-adocao"],
         faq=[("A IA erra?", "Pode errar. Por isso o agente começa em um escopo pequeno, trabalha com revisão humana nos pontos críticos e registra o que fez. A autonomia só aumenta depois que o resultado se prova."),
              ("Meus dados vão parar em ferramentas de terceiros?", "Combinamos antes quais ferramentas entram e como os dados são tratados em cada uma. Isso fica por escrito na proposta.")]),
    dict(slug="atendimento-inteligente", title="Atendimento inteligente", art="chat",
         short="WhatsApp, Instagram e site respondendo, qualificando e agendando, com a equipe entrando quando importa.",
         head="O cliente escreve a qualquer hora. Alguém precisa responder.",
         lead="Montamos um atendimento que responde as dúvidas comuns, coleta as informações certas, agenda e passa a conversa a uma pessoa quando for o caso, sempre com o histórico junto.",
         signs=["Mensagens ficam sem resposta fora do horário.", "A equipe repete as mesmas respostas o dia inteiro.",
                "Clientes faltam ao horário marcado, sem avisar.", "Ninguém sabe quantos contatos viraram venda."],
         deliver=["Atendimento no WhatsApp, Instagram e site", "Respostas às dúvidas frequentes, no tom da sua empresa",
                  "Agendamento e confirmação automáticos", "Lembretes para reduzir faltas",
                  "Passagem para atendente humano, com o histórico da conversa", "Painel das conversas e dos contatos"],
         start="As perguntas mais frequentes respondidas automaticamente, mais o agendamento, funcionando em um canal.",
         related=["vendas-e-crm", "agentes-de-ia", "dados-e-paineis"],
         faq=[("O cliente vai saber que está falando com um robô?", "Sim. O atendimento automático se identifica e sempre deixa o caminho aberto para falar com uma pessoa."),
              ("Funciona com o WhatsApp oficial?", "Quando o caso pede, trabalhamos com a API oficial do WhatsApp e explicamos na proposta as regras e os custos da plataforma.")]),
    dict(slug="dados-e-paineis", title="Dados e painéis", art="data",
         short="Os números da operação num lugar só, atualizados sozinhos, com alerta quando algo foge do normal.",
         head="Decidir com número exige que o número exista.",
         lead="Juntamos os dados que hoje estão espalhados, montamos painéis que o gestor entende de relance e avisamos quando algo foge do esperado. Cada indicador tem definição escrita, para ninguém discutir de onde saiu.",
         signs=["O relatório do mês chega quando o mês já acabou.", "Cada área tem um número diferente para a mesma pergunta.",
                "Os problemas só aparecem quando o cliente reclama.", "O caixa dos próximos meses é um palpite."],
         deliver=["Painéis executivos e operacionais", "Pipeline que reúne dados de sistemas, planilhas e formulários",
                  "Indicadores de produção para indústrias: refugo, retrabalho, paradas, e controle estatístico (CEP, Pareto) quando o caso pede",
                  "Previsão de caixa e de demanda", "Alertas de anomalia por WhatsApp ou e-mail", "Definição escrita de cada indicador"],
         start="Um painel com os poucos números que o dono mais pergunta, alimentado automaticamente.",
         related=["automacao-de-processos", "sistemas-sob-medida", "treinamento-e-adocao"],
         faq=[("Preciso ter os dados organizados antes?", "Não. Organizar faz parte do trabalho. O diagnóstico diz o que dá para medir hoje e o que precisa começar a ser coletado."),
              ("Que ferramenta de painel vocês usam?", "Escolhemos conforme o seu caso e o que você já tem. A conta e os dados ficam com você.")]),
    dict(slug="sistemas-sob-medida", title="Sistemas sob medida", art="system",
         short="Quando nenhuma ferramenta pronta resolve, construímos o software da sua operação, e ele é seu.",
         head="Alguns processos não cabem em sistema de prateleira.",
         lead="A MODTRAX, empresa do nosso grupo, desenvolve software sob medida com inteligência artificial: sistemas de gestão, CRMs, portais e aplicativos internos. O código e a documentação são entregues a você.",
         signs=["Você adaptou uma ferramenta pronta até ela virar um monstro de gambiarras.", "O sistema atual não conversa com o resto.",
                "O seu processo é diferente, e é isso que diferencia a empresa.", "Você paga por recursos que nunca usa."],
         deliver=["Sistemas de gestão e controle operacional", "CRMs e portais para clientes e fornecedores",
                  "Aplicativos internos, inclusive para equipes de campo", "Integração com os sistemas que continuam",
                  "Código-fonte e documentação entregues a você", "Manutenção e evolução combinadas por escrito"],
         start="Um módulo que resolve o gargalo mais caro, no ar antes de qualquer decisão sobre o sistema inteiro.",
         related=["automacao-de-processos", "vendas-e-crm", "dados-e-paineis"],
         faq=[("Fico preso a vocês depois?", "Não. O código e a documentação são entregues a você, e a hospedagem pode ficar numa conta sua, se preferir."),
              ("Quanto custa?", "Depende do escopo. Fechamos escopo e valor por escrito antes de começar, para não haver surpresa no meio do caminho.")]),
    dict(slug="vendas-e-crm", title="Vendas e CRM", art="funnel",
         short="Funil organizado, follow-up que não esquece ninguém e inteligência sobre quem vale a pena procurar.",
         head="Venda se perde nos detalhes.",
         lead="O orçamento que ninguém retomou, o contato que sumiu no meio da conversa. Organizamos o funil, ligamos o WhatsApp ao CRM e usamos IA para priorizar, lembrar e preparar a abordagem.",
         signs=["Os contatos estão espalhados entre WhatsApp, planilha e a cabeça do vendedor.", "O orçamento foi enviado e nunca mais retomado.",
                "Você não sabe de onde vêm os seus melhores clientes.", "Prospectar toma o tempo de quem deveria estar fechando."],
         deliver=["CRM com funil de vendas ligado ao WhatsApp", "Follow-up com lembretes e mensagens automáticas",
                  "Prospecção apoiada por IA, dentro da LGPD: pesquisa de empresas e preparação da abordagem",
                  "Inteligência comercial: quem comprou, quando, e o que tende a comprar em seguida",
                  "Relatório do funil e da origem dos clientes", "Roteiros e propostas padronizados"],
         start="Um funil mínimo configurado e o follow-up automático dos orçamentos parados.",
         related=["atendimento-inteligente", "presenca-e-demanda", "sistemas-sob-medida"],
         faq=[("Vocês vendem por nós?", "Não. Montamos a estrutura e as rotinas para o seu time vender melhor. Quem fecha a venda é você."),
              ("Qual CRM vocês usam?", "O que você já tem, uma ferramenta que sirva melhor ao seu caso ou, quando fizer sentido, um CRM sob medida.")]),
    dict(slug="presenca-e-demanda", title="Presença e demanda", art="presence",
         short="Site, conteúdo e anúncios ligados ao CRM, para o interesse virar conversa e a conversa virar venda.",
         head="Site que não gera contato é custo.",
         lead="Cuidamos da frente que traz demanda: site, páginas de captação, conteúdo, mídia paga e busca, sempre ligada ao funil, para você saber o que está funcionando. O estúdio criativo da SOMOSTRAX continua aqui, nas peças que a sua campanha pede.",
         signs=["O site existe, mas ninguém sabe se gera contato.", "Você investe em anúncio sem saber o retorno.",
                "A empresa aparece pouco quando procuram no Google ou perguntam a uma IA.", "O conteúdo só sai quando sobra tempo."],
         deliver=["Sites e páginas de captação feitos para converter", "Conteúdo e calendário editorial, com apoio de IA e revisão humana",
                  "Mídia paga com acompanhamento do custo por contato", "SEO e GEO: ser encontrado no Google e citado por assistentes de IA",
                  "Rastreamento ligado ao CRM", "Peças criativas (design, vídeo, motion) quando a campanha pede"],
         start="Uma página de captação com rastreamento, ligada ao CRM, para medir o primeiro resultado.",
         related=["vendas-e-crm", "atendimento-inteligente", "dados-e-paineis"],
         faq=[("Vocês ainda fazem design e vídeo?", "Sim. A SOMOSTRAX começou como estúdio criativo, e a criação segue como parte desta frente."),
              ("Garantem posição no Google?", "Não. Ninguém sério garante posição. Medimos o que dá para medir e mostramos a evolução.")]),
    dict(slug="treinamento-e-adocao", title="Treinamento e adoção", art="people",
         short="O time usando de verdade: capacitação, regras de uso de IA e segurança de dados.",
         head="Ferramenta nova só ajuda quando a equipe usa.",
         lead="Treinamos as pessoas, definimos o que a IA pode e não pode fazer na sua empresa e deixamos cada processo escrito, para continuar funcionando sem a gente.",
         signs=["Compraram a ferramenta e o time voltou para a planilha.", "Cada pessoa usa IA de um jeito, com dados da empresa.",
                "Não existe regra sobre o que pode ser enviado a um assistente de IA.", "Só uma pessoa sabe operar o sistema."],
         deliver=["Oficinas práticas para gestores e equipes", "Treinamento nas ferramentas que entregamos",
                  "Política de uso de IA e proteção de dados", "Guias e vídeos curtos de cada processo",
                  "Acompanhamento combinado por escrito nas primeiras semanas", "Material para treinar quem entrar depois"],
         start="Uma oficina prática com o time, usando situações reais da rotina da empresa.",
         related=["agentes-de-ia", "automacao-de-processos", "dados-e-paineis"],
         faq=[("O treinamento é um serviço separado?", "Pode ser. Recomendamos incluir em todo projeto, porque é o que faz a mudança durar."),
              ("Vocês ajudam com a LGPD?", "Ajudamos a organizar o uso de dados nos processos em que atuamos. Não substituímos assessoria jurídica.")]),
]
FR = {f["slug"]: f for f in FRONTS}
LABEL = {f["slug"]: f["title"] for f in FRONTS}

# ---------------------------------------------------------------- COMPROMISSOS
COMMIT = [
    ("Seus dados são seus.", "Assinamos NDA antes de qualquer acesso, e cada pessoa que trabalha no seu projeto assina também."),
    ("Sem lock-in.", "Código, documentação e contas ficam com você. Se quiser ir embora, leva tudo."),
    ("Escopo e valor por escrito, antes.", "Nada é cobrado fora do que foi combinado e aceito por você."),
    ("A pessoa decide, a IA ajuda.", "Onde o erro custa caro, o agente propõe e uma pessoa confirma."),
    ("Só prometemos o que dá para medir.", "Não garantimos resultado que depende do mercado ou de terceiros. Mostramos o antes e o depois do que foi medido."),
]

# ---------------------------------------------------------------- RELATÓRIO (modelo do que o diagnóstico entrega)
REPORT = [
    ("O que entendemos", "O resumo da sua operação, nas nossas palavras, para você corrigir o que estiver errado."),
    ("3 ineficiências encontradas", "Onde o tempo, o dinheiro ou o cliente estão se perdendo, com o que vimos que causa isso."),
    ("2 quick wins recomendados", "Os dois primeiros passos que dão retorno rápido, com o que cada um exige."),
    ("Viabilidade", "O que dá para fazer, o que não dá e o que ainda precisamos saber. Se a resposta for “não precisa de IA”, está escrito aqui."),
    ("Próximo passo", "Escopo e valor do primeiro projeto, para você aprovar ou recusar sem pressa."),
]

# ---------------------------------------------------------------- CENÁRIOS ILUSTRATIVOS (não são clientes)
SCENARIOS = [
    dict(slug="industria", title="Indústria de médio porte",
         today="Os pedidos chegam por e-mail e WhatsApp, a produção é acompanhada em planilha e os indicadores saem só no fim do mês.",
         map="Do pedido à expedição, passando por compras, produção e qualidade.",
         win="Um agente que lê o pedido e lança no sistema, e um painel de refugo, retrabalho e paradas.",
         fronts=["agentes-de-ia", "dados-e-paineis"], seed="Somos uma indústria. Os pedidos chegam por e-mail e WhatsApp e o acompanhamento da produção é em planilha."),
    dict(slug="clinica", title="Clínica ou consultório",
         today="A recepção responde mensagens o dia todo, há faltas sem aviso e ninguém sabe de onde vêm os pacientes novos.",
         map="Da primeira mensagem ao retorno do paciente.",
         win="Atendimento no WhatsApp com agendamento, confirmação e lembrete automáticos.",
         fronts=["atendimento-inteligente", "presenca-e-demanda"], seed="Temos uma clínica. A recepção responde mensagens o dia todo e há muitas faltas sem aviso."),
    dict(slug="comercio", title="Comércio ou distribuidora",
         today="Os orçamentos vão por WhatsApp e nunca são retomados, e o estoque e o financeiro vivem em planilhas separadas.",
         map="Do orçamento ao recebimento.",
         win="Um funil com follow-up automático dos orçamentos parados.",
         fronts=["vendas-e-crm", "automacao-de-processos"], seed="Somos um comércio. Os orçamentos vão por WhatsApp e ninguém retoma. Estoque e financeiro estão em planilhas diferentes."),
    dict(slug="servicos-tecnicos", title="Prestador de serviços técnicos",
         today="As ordens de serviço ainda são em papel, e a equipe externa não tem acesso ao histórico do cliente.",
         map="Do chamado ao fechamento da ordem de serviço.",
         win="Ordem de serviço digital, em um aplicativo simples para a equipe de campo.",
         fronts=["sistemas-sob-medida", "automacao-de-processos"], seed="Prestamos serviços técnicos. As ordens de serviço ainda são em papel e a equipe de rua não vê o histórico do cliente."),
]

# ---------------------------------------------------------------- FAQ geral
FAQ = [
    ("O diagnóstico é gratuito mesmo?", "É. Uma conversa de 60 minutos e um relatório escrito, sem custo e sem obrigação de contratar nada."),
    ("Preciso ser grande ou ter sistema?", "Não. Atendemos de quem roda tudo em planilha a quem já tem ERP. O porte muda o tamanho do projeto, não a conversa."),
    ("Quanto custa um projeto?", "Depende do escopo, e por isso não publicamos tabela. Depois do diagnóstico você recebe escopo e valor por escrito, e só começamos com o seu aceite."),
    ("Vocês fazem tudo sozinhos?", "Cada projeto tem um responsável que conduz do início ao fim e chama especialistas conforme a necessidade. Todos trabalham sob NDA, e você fala sempre com a mesma pessoa."),
    ("E se a IA não for a resposta?", "Nós dizemos. Parte dos problemas se resolve com um ajuste de processo ou uma planilha melhor, e o relatório vai apontar isso."),
    ("Onde vocês atuam?", "Atendemos de forma remota. Quando o projeto pede, combinamos visita presencial, principalmente na região de Porto Alegre."),
]

# ---------------------------------------------------------------- SOBRE
PRINCIPLES = [
    ("Olhamos o trabalho como ele é.", "O processo que existe de verdade quase nunca é o que está no manual. Começamos por ele."),
    ("Começamos pequeno e em produção.", "Uma coisa funcionando na rotina vale mais que um plano grande e distante."),
    ("Tudo por escrito.", "Relatório, escopo, valor, regras de uso. O que foi combinado fica registrado."),
    ("Pessoas e IA, cada uma onde é melhor.", "A IA lê, cruza e rascunha. As pessoas decidem e se relacionam com o cliente."),
]

# ---------------------------------------------------------------- FORMULÁRIO
FORM_FRONTS = [(f["slug"], f["title"]) for f in FRONTS] + [("nao-sei", "Não sei, quero ajuda para descobrir")]
SEGMENTOS = ["Indústria", "Comércio", "Distribuição e atacado", "Serviços", "Saúde e bem-estar", "Educação", "Construção e imóveis",
             "Transporte e logística", "Alimentação", "Outro"]
PORTES = ["Só eu", "2 a 10 pessoas", "11 a 50 pessoas", "51 a 200 pessoas", "Mais de 200 pessoas"]
INICIO = ["O quanto antes", "Neste mês", "Nos próximos 3 meses", "Só estou conhecendo"]

# ---------------------------------------------------------------- CASO 01 (só o que Giuliano Ascari confirmou em 26/11/2026)
# Regras: nenhum nome de cartório, nenhuma causa da perda (não detalhar), "alto renome" fora, número de pessoas da equipe não informado.
CASE01 = dict(
    tag="Caso 01", sector="Cartório de notas",
    title="Do fechamento de um dia inteiro a 40 minutos, num cartório de notas.",
    credit="Projeto da SOMOSTRAX, desenvolvido pela equipe da MODTRAX. O nome do cartório não é divulgado.",
    before=["Um cartório de notas com faturamento médio de R$ 800 mil por mês. A conferência era feita em planilhas e no sistema do cartório, que falhava muito, e o controle ficava frágil.",
            "Fechar o dia anterior levava um dia inteiro. A perda financeira era de R$ 70 mil a R$ 120 mil por mês."],
    did=["Desenhamos e construímos o Caixa Certo, um sistema web de gestão financeira sob medida para a operação de cartórios. Ele cobre controle financeiro, movimentações de caixa, fechamentos diários, pagamentos, depósitos, certidões, contas a prazo e acompanhamento de valores pendentes.",
         "Do estudo ao fim da implantação, foram quatro meses. O desenvolvimento aconteceu ao longo de 2026, com a equipe própria da MODTRAX, que reuniu consultoria financeira, consultoria de IA, engenharia de IA, engenharia de programação, back-end e front-end.",
         "Usamos IA como apoio ao desenvolvimento (Google AI Studio e ChatGPT), sobre React, TypeScript, Firebase Authentication e Cloud Firestore. O trabalho incluiu levantamento de necessidades, regras de negócio, revisão de código, testes automatizados e validação de segurança com o Firebase Emulator."],
    after=["O relatório do dia anterior passou a sair em 40 minutos, e a conferência consegue localizar diferenças de centavos. Em novembro de 2026, mês ainda em andamento, a perda financeira foi de R$ 27, com o faturamento no mesmo patamar.",
           "Na rotina medida no setor de escrituras, o tempo médio caiu 74%."],
    # (o que medimos, antes, depois, como se lê)
    figs=[("Tempo médio de uma rotina do setor de escrituras", "cerca de 1h32 (5.538 s)", "24 min (1.440 s)",
           "1.440 ÷ 5.538 = 26%. O tempo ficou 74% menor, o que equivale a cerca de 3,8 vezes mais rápido (5.538 ÷ 1.440)."),
          ("Relatório do dia anterior", "um dia inteiro", "40 minutos",
           "Não temos as horas exatas do antes, por isso não calculamos percentual."),
          ("Perda financeira", "R$ 70 mil a R$ 120 mil por mês", "R$ 27 em novembro de 2026",
           "Novembro estava em andamento em 26/11/2026. Faturamento médio de R$ 800 mil por mês, no mesmo patamar.")],
    notes=["Números informados pela equipe do projeto, a partir da operação do cliente. O tempo médio vem de várias execuções.",
           "A perda de novembro é parcial. Atualizamos este caso quando o mês fechar.",
           "Não detalhamos a origem dos valores de perda.",
           "Cada operação é diferente. Estes números descrevem este projeto e não são uma garantia para outro."],
)

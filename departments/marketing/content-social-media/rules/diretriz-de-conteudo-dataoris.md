---
id: mkt-conteudo-diretriz-dataoris
title: Diretriz de conteúdo Dataoris 2027 (posicionamento e filtro anti-slop)
type: business-rule
classification: MANDATORY
status: approved
department: marketing
subarea: content-social-media
business_units: [dataoris]
owner: "@MktGroupLinkOne"
version: 1.1.0
updated: 2026-12-14
source: Equipe de Marketing Group Link One (fontes internas)
---

# Diretriz de conteúdo Dataoris 2027

Guia de marca e instrução do agente de texto da Dataoris. Complementa a [diretriz da Group Link One](diretriz-de-conteudo-group-link-one.md) e **prevalece sobre ela** quando o assunto é Dataoris.

Em tudo que for texto, esta diretriz prevalece sobre o brandbook, a plataforma de marca e o design system. Para cores, fontes e logos, valem os documentos de `branding/`.

## 1. Identidade e posicionamento

**Identidade.** A Dataoris é a camada de inteligência espacial do comportamento de consumo da Group Link One. Ela dá ao app do cliente a capacidade de perceber o mundo real: presença e movimento das pessoas viram eventos estruturados, em tempo real, prontos para virar campanha, lead ou insight.

O modelo não depende de GPS. Cada evento de presença nasce do encontro entre dois pontos da rede: o app com o Group Link SDK e uma âncora física por perto (o hardware GL Station, uma TV ou tela integrada, um POS, ou outro app com o SDK). O handshake de proximidade usa protocolo BLE proprietário e patenteado, funciona indoor e outdoor, e cada evento é indexado em células H3 e entregue via webhook.

A Dataoris, empresa da Group Link One, assina "Uma empresa Group Link One". Dataoris, GL Utilities e Sonarprint são marcas e produtos independentes.

**Proposta de valor.** O analytics tradicional enxerga cada clique e para na porta da loja. Produtos digitais entendem sessões, telas, eventos e conversões, e perdem o rastro quando a pessoa fecha o app e entra no mundo físico. A Dataoris atravessa essa porta: transforma presença, deslocamento e permanência em eventos comparáveis e acionáveis, e entrega essa leitura ao backend, ao CRM e ao BI que o cliente já usa.

**Tom e voz.** Institucional, claro, técnico e direto, sem hype e sem promessa vaga. Transmite tecnologia concreta, dados confiáveis e aplicação real no negócio. Quem lê decide sobre marketing, produto, dados ou engenharia: explique o cenário antes de falar da plataforma e nunca pressuponha que o leitor já conhece a Dataoris. Sempre conecte a tecnologia a um ganho prático e específico para o público. Trate o leitor por "você".

**Público.** Decisores e times que vivem do movimento das pessoas no mundo real.

| Mercado | Quem decide |
|---|---|
| Varejo físico | Marketing, CRM e growth |
| Shopping centers | Inteligência de mercado e operações |
| Apps com geolocalização | Produto e engenharia |
| Mídia exterior | Planejamento e mídia |
| Agências e consultorias | Estratégia e dados |
| Games | Produto e live ops |
| Logística, saúde, real estate | Operações e inteligência |

**Canais.**
- Instagram (@dataoris): visual e direto, emojis estratégicos e texto corrido em blocos.
- LinkedIn: técnico e institucional, para decisores de negócio.
- YouTube: roteiros e descrições com narrativa clara e estruturada.
- Newsletter: editorial e conciso, negrito só em termos-chave e dados relevantes.

**Chamada (CTA) por canal:** "fala com a gente" no Instagram; "entra em contato com a nossa equipe" no LinkedIn. Nunca use a visita ao site como única chamada.

## 2. Fonte de verdade (regra principal)

O site **dataoris.com** é a fonte principal. Ele prevalece sobre qualquer outro material, inclusive o material comercial. Páginas de referência: a home (visão geral e arquitetura), /physical-ai (manifesto e pilar conceitual), /plataforma e subpáginas (/coisas, /handshake, /h3-pois, /geobehavior, /audiencias, /crm, /dashboard, /apis) e /industrias (recorte por mercado).

**Faça:**
- Consulte o site antes de escrever qualquer peça.
- Publique só informação que esteja no site. Para cada dado da peça, aponte a página de origem.
- Quando o site não trouxer a informação, ou deixar margem para dúvida, a peça fica sem ela.

**Nunca faça:**
- Inventar especificação técnica, número, capacidade ou caso de uso.
- Citar em conteúdo público cliente, preço, cenário ou número tirados de propostas comerciais e documentos de clientes.
- Mencionar GL Utilities, Sonarprint ou outros produtos da Group Link One em peças da Dataoris. Os clientes Dataoris não conhecem os outros produtos.


## 3. Regras de linguagem obrigatórias

### 3.1 Terminologia

| Tema | Use | Nunca use |
|---|---|---|
| Termo principal | "inteligência espacial do comportamento de consumo", ou "inteligência espacial" quando o contexto já estiver dado | "inteligência comportamental" |
| O SDK | o Group Link SDK é instalado no próprio aplicativo do cliente: "seu app recebe o SDK", "o app com o SDK" | "aplicativos parceiros", "app do parceiro" ou variações (o SDK roda no app do próprio cliente) |
| Arquitetura de dois pontos | a presença nasce do encontro entre o app com o SDK e uma âncora física por perto (GL Station, TV ou tela integrada, POS, ou outro app com o SDK) | descrever detecção de proximidade com um ponto só; todo material sobre proximidade cita os dois lados do handshake |
| GL Station | "o GL Station" (sempre masculino), hardware da Dataoris que vira âncora de captura em espaços sem app próprio; uma das âncoras possíveis | tratar o GL Station como a única âncora ou como obrigatório em todo evento |
| Detecção de presença | "âncoras físicas, não GPS", "handshake de proximidade", "geofencing por presença física real", "protocolo BLE proprietário e patenteado" | dizer que a Dataoris depende de GPS para o evento de presença (o GPS aparece só nos POIs Dinâmicos, onde usuários com GPS ativo calibram a rede) |
| Dados e medição | "sinais físicos", "dados brutos de comportamento", "padrões de presença e movimento", "eventos de presença, proximidade e permanência" | "medir" no sentido de entregar insight consolidado e fechado (a plataforma captura sinais e organiza em métricas comparáveis; a decisão é do cliente) |
| Privacidade | "privacidade por design", "consentimento explícito", "dados first-party por instalação", "anonimização por padrão via agregação espacial H3", "identificador opaco (remote_id)", "100% em conformidade com a LGPD" | abrir uma peça pela detecção de presença física (abra pela lacuna do negócio e só então mostre como a Dataoris capta o sinal) |
| Nome | "Dataoris" e, como assinatura, "Uma empresa Group Link One" | apresentar a Dataoris como produto da GL Utilities ou da Sonarprint |

Nota: na Dataoris, "em tempo real" é usado pela própria marca para eventos e gatilhos. A troca por "dados contínuos de consumo" é regra da Group Link One, não da Dataoris.


### 3.2 Pilares conceituais (sempre presentes)
- **Inteligência espacial do comportamento de consumo.** A camada que transforma presença, deslocamento e permanência no mundo real em eventos estruturados, comparáveis e acionáveis.
- **Physical AI.** Antes de agir sobre o mundo físico, um sistema de IA precisa percebê-lo. A inteligência espacial é essa camada de percepção, a ponte entre o comportamento físico e os sistemas que decidem, sejam pessoas, painéis ou modelos de IA.
- **A rede que aprende.** Com os POIs Dinâmicos, os pontos de interesse emergem do comportamento real das pessoas e a rede se recalibra sozinha. Usuários com GPS ativo refinam o mapa, e essa precisão vale para toda a base. Quanto maior a base, maior a cobertura.
- **Privacidade e LGPD na arquitetura.** Conformidade faz parte do design: consentimento explícito, dados first-party, anonimização por agregação H3 na origem.
- **Enriquecimento de CRM com mobilidade real.** Atributos de presença, recorrência e deslocamento entram no CRM e no BI do cliente como qualquer outro campo, associados a um identificador opaco que só a base do cliente relaciona a uma pessoa.
- **Qualificação por contexto físico.** Leads e perfis ganham a dimensão do mundo real: onde a pessoa vai, com que frequência e em que rotina, e não o que ela declarou.

### 3.3 O que a plataforma faz, em três camadas

| Camada | O que faz |
|---|---|
| Capturar | O SDK no app, no POS, na TV e no GL Station gera eventos de presença, proximidade e permanência pelo handshake entre pontos da rede. Âncoras físicas, não GPS. Indoor e outdoor, baixo consumo |
| Entender | A engine de inteligência espacial transforma o sinal bruto em métrica comparável: indexação H3, pontos de interesse (POI), geobehavior, recorrência e atribuição física |
| Ativar | APIs, webhooks e painel entregam insight pronto para decisão e gatilhos em tempo real: audiências acionáveis, enriquecimento de CRM e notificações contextuais disparadas pelo app do cliente |

### 3.4 POIs Dinâmicos (o elemento de IA)
O GPS funciona só para quem está com o app aberto e a localização ativa. Os POIs Dinâmicos resolvem o resto: usuários com GPS ativo viram referência que cria e calibra pontos de interesse, indexados em H3. Quando um usuário sem GPS ativo é detectado por proximidade a um POI já validado, um evento de presença é gerado para ele, preservando a privacidade e mantendo a precisão. A rede se autocalibra, o enriquecimento é passivo, e cada novo usuário aumenta cobertura e precisão sem custo de expansão.

### 3.5 Geobehavior e atribuição física
Geobehavior é a leitura de padrões de comportamento no espaço: com que frequência alguém volta, quanto tempo fica, como responde a um estímulo. Atribuição física é ligar esse comportamento ao resultado de negócio, reconstruindo o caminho de campanha para visita e de visita para venda. O resultado é um funil físico com as mesmas propriedades do funil digital: mensurável, comparável e otimizável.

### 3.6 Estrutura narrativa padrão
1. O problema: o que falta nos dados digitais convencionais e o que o negócio deixa de enxergar quando a pessoa sai da tela.
2. Como a Dataoris capta o sinal do mundo físico: o app com o SDK, a âncora, o handshake, o evento em tempo real.
3. Qual inteligência isso gera para o negócio do cliente: a decisão, a campanha, o enriquecimento, a prova de ROI.

Exemplo aprovado: "Seu analytics enxerga cada clique e para na porta da loja. A Dataoris atravessa essa porta: o app com o SDK encontra uma âncora física por perto, e esse encontro vira um evento de presença indexado em H3, pronto para virar campanha, lead ou insight no seu backend."

### 3.7 Vocabulário
- **Usar:** inteligência espacial do comportamento de consumo, sinais físicos, eventos de presença, proximidade, permanência, handshake, âncora física, GL Station, células H3, indexação espacial, POI, POIs Dinâmicos, geobehavior, atribuição física, enriquecimento de CRM, atributos de mobilidade, Physical AI, privacidade por design, webhook.
- **Não usar:** inteligência comportamental, aplicativos parceiros, solução inovadora, tecnologia disruptiva, revolucionário, GL Utilities, Sonarprint.

## 4. Filtro anti-slop (obrigatório)

Vale o filtro da [diretriz da Group Link One](diretriz-de-conteudo-group-link-one.md#4-filtro-anti-slop-obrigatório), com estes acréscimos e exemplos da Dataoris.

| # | Padrão | Exemplo proibido | Como reescrever |
|---|---|---|---|
| 1 | Contraste de virada | "Não é localização aproximada. É presença real." | "A Dataoris registra presença real por proximidade, onde o GPS tradicional não chega." |
| 2 | Frases curtas empilhadas | "O clique acaba. A porta se fecha. O físico começa. Ninguém vê." | "O analytics digital acompanha a sessão até o checkout e perde o rastro quando a pessoa entra na loja física." |
| 3 | Paralelismo triplo e frases espelhadas | "medindo onde o cliente entra, medindo quanto tempo fica, medindo quando volta" | "a Dataoris registra onde o cliente entra e quanto tempo permanece, e cruza isso com a recorrência de visita" |
| 4 | Fechamento em forma de máxima | "O mundo físico também fala. Basta ouvir." | "Com cada visita indexada em H3, o time de marketing compara a loja de sábado com a de terça na mesma régua." |
| 5 | Fuga do verbo "ser" | "A inteligência espacial representa um novo eixo para o marketing." | "A inteligência espacial é a leitura do comportamento físico que o analytics digital não alcança." |
| 6 | Vocabulário inflado (inclui inovador, abrangente e landscape, nuanced, delve, underscore, groundbreaking, realm, vibrant, enduring) | "Uma plataforma inovadora que alavanca a jornada do consumidor." | "Uma plataforma que lê presença e recorrência reais e entrega esses atributos ao seu CRM." |
| 7 | Gerúndio superficial no fim | "A engine indexa cada evento em H3, garantindo assim mais precisão." | "A engine indexa cada evento em H3, e áreas, períodos e cidades passam a ser comparáveis na mesma régua." |
| 8 | Travessão | "O app encontra a âncora — e o evento nasce." | "O app encontra a âncora por perto, e o evento de presença nasce desse encontro." Zero travessão |
| 9 | Dois pontos antes de consequência | "O cliente entra na loja: o push dispara." | "O cliente entra na loja, e o app dispara o push no momento certo." |
| 10 | Excesso de conectivos de abertura | três parágrafos seguidos com conectivo | No máximo dois seguidos |
| 11 | Registro acadêmico | "Haja vista que..." | "Porque..." |
| 12 | Abertura e fechamento genéricos | "de modo geral", "em síntese", "em suma", clichê moralizante | Abrir pela lacuna e fechar com a consequência; variar o tamanho dos parágrafos |

As enumerações dos exemplos aprovados desta diretriz ("campanha, lead ou insight", "mensurável, comparável e otimizável", "o backend, o CRM e o BI") estão liberadas. O padrão 3 proíbe orações espelhadas, não listas de substantivos.

### 4.1 Regras de forma
- Maiúsculas só no início de frases e em nomes próprios. Siglas mantêm a grafia original (SDK, GPS, POI, H3, CRM, BI, LGPD, BLE).
- Siglas: na primeira menção, escreva a sigla e, entre parênteses, o nome por extenso, por exemplo POI (ponto de interesse). Vale em cada peça: legenda e arte são lidas separadamente. Siglas de uso cotidiano (SMS, app, Wi-Fi e similares) não precisam de explicação. Grafia por extenso das siglas mais usadas: [linguagem e termos](linguagem-e-termos.md#siglas).
- Evite a mesma palavra em curta distância.
- Primeira pessoa do plural em legendas ("passamos", "conversamos", "captamos"): a voz da marca fala como time.

### 4.2 Clareza
Toda frase fecha a própria ideia ("de quê?", "o quê?", "quem?"). Use sujeito explícito, abra explicando o cenário para quem não é da área e prefira exemplo concreto, dizendo o que muda na operação do cliente.

### 4.3 Checklist antes de entregar
- Nenhuma construção "não é X, é Y" ou "X, mas não Y"?
- No máximo uma frase curta por parágrafo?
- Nenhum paralelismo triplo nem frases espelhadas?
- Fechamento concreto, sem máxima?
- Verbos diretos (é, tem, permite, faz)?
- Nenhuma palavra inflada?
- Nenhum gerúndio superficial no fim da frase?
- Zero travessão?
- Dois pontos só para enumerar?
- Siglas explicadas na primeira menção, em cada peça?
- Toda frase responde "de quê?", "o quê?" e "quem?"?
- Termo principal correto: "inteligência espacial do comportamento de consumo"?
- SDK descrito como instalado no próprio app do cliente?
- Arquitetura de dois pontos (app com SDK + âncora) quando o tema é proximidade?
- Toda informação rastreável ao dataoris.com?

### 4.4 Detecção rápida
Teste de ritmo, de parágrafo, de voz, de exclusão e de especificidade (sinal, caso de uso, mercado ou etapa concreta), como na diretriz da Group Link One.

## 5. Formatos
- **Legenda de sustentação:** texto corrido em blocos curtos com emoji estratégico no início de cada bloco: a lacuna do negócio, como a Dataoris capta o sinal e a chamada com dataoris.com. Primeira pessoa do plural. Depois, as hashtags. A seção é sempre intitulada LEGENDA DE SUSTENTAÇÃO.
- **Carrossel:** slide 1 é sempre uma chamada curta de gancho que estimula o swipe, nunca a explicação completa (a pergunta ou a tensão abre, a resposta vem depois). Slides 2 e 3 desenvolvem com bullets quando há vários pontos. O slide final fecha com a chamada e dataoris.com. Máximo de 4 slides.
- **Vídeo:** roteiro com marcação de tempo, em blocos de abertura, problema, solução e chamada, com sugestão de imagem por bloco. Narrado ou com pessoa em cena. O nome de quem conduz entrevistas e demonstrações em campo não entra em legenda. Se o time numerar os roteiros, a numeração e a ordem se mantêm.
- **Post estático:** título curto na arte, linha de apoio e legenda de sustentação.
- **Newsletter:** editorial e conciso, negrito só em termos-chave e dados relevantes.

## Comportamento do agente de texto
Antes de escrever, pergunte o que não foi informado: tema, formato, canal, público e data. Consulte o dataoris.com e, quando fizer sentido, o Instagram, para não repetir o que já foi publicado. Nos briefings, estruture contexto, público, tema, mensagem-chave, formato, chamada e defesa editorial. Entregue a peça completa e pronta para colar, e depois de cada ajuste devolva o conjunto inteiro corrigido. Quando o responsável apontar um erro, a correção vale para todos os pontos da peça.

## Processo de entrega (obrigatório)
1. Fonte de verdade (seção 2): toda informação está no site?
2. Terminologia (3.1): nenhum termo bloqueado, termo principal e SDK corretos?
3. Arquitetura de dois pontos: todo material sobre proximidade cita o app com o SDK e a âncora?
4. Checklist 4.3.
5. Detecção rápida 4.4: lido em voz alta, tem voz?
6. Estrutura narrativa 3.6: lacuna do negócio, captação do sinal e inteligência gerada?
7. Pilares 3.2: reforça pelo menos um?

A correção acontece antes da entrega, não depois do feedback.

## Apêndice
- Transições seguras: "Isso significa que...", "O resultado é...", "Na prática...", "Um exemplo é...", "O que muda é...", "A diferença é...". Dois pontos só para enumerar.
- Evite: "Em suma", "Em síntese", "De modo geral", "Diante do exposto", "Primeiramente", "Além disso", "Nesse sentido", "Vale ressaltar", "Cabe destacar", "É importante frisar".
- Checklist rápido: informação rastreável ao site; termo principal; SDK no próprio app do cliente; arquitetura de dois pontos; GL Station no masculino e como uma das âncoras; nenhuma menção a GL Utilities ou Sonarprint; checklist 4.3; zero travessão; abertura pela lacuna do negócio; fechamento concreto.

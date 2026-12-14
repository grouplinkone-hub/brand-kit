---
id: brand-group-link-one-design-system
title: Design system — GL One DS (interfaces)
type: brand
classification: MANDATORY
status: in_review
department: marketing
subarea: branding
business_units: [group-link-one, utilities]
owner: "@MktGroupLinkOne"
version: 0.2.0
updated: 2026-12-09
source: Equipe de Marketing Group Link One (fontes internas)
---

# Design system — GL One DS (interfaces)

> Fonte oficial: GL One DS (acesso por conta da organização). Em caso de divergência com este resumo, vale o design system. O resumo existe para agentes e colaboradores saberem **quando** e **como** usá-lo.

## Precedência
**O GL One DS prevalece sobre qualquer outra definição de estilo registrada em Branding**: paleta, tipografia, espaçamento, raios, sombras, layout, ícones, estilo de imagem e regras de conteúdo da interface. Isso vale para o brandbook, para a plataforma da marca e para qualquer outro documento da subárea.

- Onde o GL One DS define um atributo, use o valor dele, mesmo que outro documento diga diferente.
- Onde o GL One DS é omisso (por exemplo, assinatura de produto, tamanho mínimo do logo em pixels, formatos de impressão e CMYK), valem os demais documentos de Branding.
- Vale para a Group Link One e para a BU Utilities. Dataoris e Sonarprint têm cada uma o seu design system, que prevalece quando o assunto é aquela BU: [Dataoris DS](../dataoris/design-system.md) e [Sonarprint DS](../sonarprint/design-system.md). O GL One DS não se aplica a elas.
- Para peças de marca (apresentações, posts, documentos), use os mesmos tokens do GL One DS. Não use valores do brandbook que o GL One DS tenha substituído (tabela abaixo).

## O que o design system contém
Tokens (cores, tipografia, espaçamento, raios, sombras, layout, z-index; temas claro e escuro), os componentes `GLOneDS` (Button, IconButton, Icon, Input, Textarea, Select, Checkbox, Radio, Switch, Card, MetricCard, StatusTag, Tag, Badge, Avatar, Tabs, Breadcrumb, SidebarNav, Pagination, Modal, Toast, Tooltip, EmptyState), a referência de layout `UtilitiesPlatform` e os ativos (logos, ícones Phosphor, ilustrações).

## Restrições para agentes e colaboradores
1. Use só os tokens, componentes e ativos do design system. Não invente cores, fontes, espaçamentos ou componentes.
2. Componentes leem apenas os tokens semânticos `color-*`, que mudam com o tema escuro. Use as rampas `gl-*` só em gráficos e ilustrações.
3. **GL Blue** (`#0033FF`, token `color-primary`) é a cor de ação: botões primários, links, navegação ativa, controles marcados. Não use Branding Blue nem as cores de destaque como fundo de botão.
4. **GL Navy** (`#201F5D`) para superfícies escuras da marca (login, tooltips, toasts), sempre com texto branco.
5. Cores de destaque (Light Blue, Light Green, Orange) e o amarelo de alerta não passam em contraste como texto sobre branco: use como preenchimento, ponto ou ícone com rótulo escuro.
6. `color-text-muted` só para metadados, placeholders e eyebrows, nunca para texto corrido (3,3:1 sobre branco).
7. No tema escuro, botões outline e ghost em GL Blue ficam abaixo de AA. Prefira botão primário preenchido.
8. Domínios de utilities têm cor própria (`color-water`, `color-gas`, `color-energy`, `color-streetlight`). Sempre use a cor junto com o ícone ou a palavra do domínio.
9. Tipografia: **Space Grotesk** para exibição e títulos H1 a H3; **Figtree** para toda a interface e corpo; **Consolas** para IDs, seriais e código. Enfatize com peso, não com tamanho novo.
10. Raios: controles 10 px, cartões 16 px, modais 24 px, pílulas e avatares totalmente arredondados. Tabelas de dados com cantos retos.
11. Bordas em vez de sombras: cartões brancos sobre o fundo `color-bg`, com borda de 1 px. Sombra forte só em modais e toasts.
12. Layout: barra lateral de 248 px (72 px recolhida), cabeçalho de 64 px, largura máxima de conteúdo de 1440 px.
13. Foco: contorno de 2 px com `color-focus-ring`. Movimento rápido e funcional (120 a 320 ms), sem animações decorativas.
14. Ícones: Phosphor Icons, peso regular, 18 a 22 px, pelo componente `Icon`. Sem emoji e sem ícones desenhados à mão.
15. Imagens: ilustrações planas nas cores da marca para onboarding e estados vazios. Sem fotos de pessoas, sem grão, sem gradientes.
16. Logos: em interfaces, use os PNG oficiais do design system; em peças de marca, vetores e impressos, use os arquivos oficiais de `resources/images/brands/group-link-one/` (do Brand DAM, com preenchimento correto). Versão positiva em fundo claro, negativa em fundo navy ou escuro. Nunca recolorir, esticar ou redesenhar; respeite a área de proteção (no mínimo a altura das letras "ONE").

## Versões de logo no GL One DS
O grupo **Logos** do GL One DS tem 6 arquivos PNG com fundo transparente. No nome dos arquivos, `pos` é a **versão positiva** e `neg` é a **versão negativa** do logo, as mesmas versões do brandbook (p. 3). Versão positiva sobre fundo claro; versão negativa sobre navy ou tema escuro.

| Arquivo | O que é | Dimensão | Uso indicado |
|---|---|---|---|
| `grouplinkone-pos.png` / `grouplinkone-neg.png` | Logotipo Group Link One (wordmark) | 1360 × 381 | Cabeçalhos, painel de login, documentos |
| `gl-one-icon-pos.png` / `gl-one-icon-neg.png` | Ícone "GL ONE" | 800 × 800 | Barra lateral recolhida, favicon, ícones de aplicativo |
| `grouplinkone-icon-pos.png` / `grouplinkone-icon-neg.png` | Ícone quadrado "GROUP LINK ONE" em três linhas | 800 × 800 | Avatares de redes sociais, telas de abertura |

O que o GL One DS **não** tem e que o brandbook ou o Brand DAM trazem: arquivos vetoriais (os SVG exportados perderam o preenchimento, por isso só há PNG), formatos de impressão em CMYK (PDF, AI, EPS), as assinaturas de Solutions e Products e as medidas de área de proteção e tamanho mínimo. Para impressos e vetores, use as cópias locais em `resources/images/brands/group-link-one/` (`digital/` e `impressao/`, com SVG, PDF, AI e EPS) ou o Brand DAM.

## Conteúdo e linguagem das interfaces
- Segunda pessoa ("você"), nunca primeira. Tom calmo, factual e direto, sem exclamações.
- Frase em caixa de sentença; MAIÚSCULAS só em eyebrows, breadcrumbs e cabeçalhos de coluna.
- Números sempre com unidade: `38,6 m³`, `1,2 MWh`, `500 dispositivos`.
- Botões começam com verbo: "Adicionar dispositivo", "Baixar relatório". Avisos destrutivos começam pela consequência.
- Escreva **Group Link One** (três palavras) e **GL One**. Nunca "GroupLink", "Grouplink" ou "GLOne". Mantenha o ® onde já aparece.
- Em português, Group Link One e GL One são **femininas**: "a GL One", "da Group Link One", "na GL One". Nunca "o GL One".

## Valores do brandbook substituídos pelo GL One DS
| Item | Brandbook 2026 (substituído) | GL One DS (vale) |
|---|---|---|
| Azul de ação, botões, links | `#0066FF` | `#0033FF` (`gl-blue`, `color-primary`) |
| `#0066FF` | primária da marca | `gl-blue-branding`: azul do logotipo, marketing e gráficos, nunca ação de interface |
| Azul-escuro | `#333366` | `#201F5D` (`gl-navy`) |
| Laranja | `#FF9966` | `#FF925B` (`gl-orange`) |
| Light Blue, Light Green, Purple | `#00DCFF`, `#00FFAA`, `#7523D7` | iguais (`gl-light-blue`, `gl-light-green`, `gl-purple`) |
| Fontes | Space Grotesk (títulos), Figtree (digital) | iguais, mais Consolas para código; escala tipográfica definida em `tokens.json` |

Os arquivos do logotipo seguem os do Brand DAM e do GL One DS; o brandbook continua sendo a referência para a área de proteção `x` e o tamanho mínimo de 20 px, já que o GL One DS não os define em pixels.

## Pendências
- O GL One DS usa o termo "dashboard" (por exemplo, "Operational dashboard"). A terminologia bloqueada da ficha de Conteúdo & Redes Sociais prevalece sobre o GL One DS (ver [linguagem-e-termos](../../../content-social-media/rules/linguagem-e-termos.md#precedência)): em qualquer texto novo, inclusive de interface, escreva "plataforma". Os exemplos do GL One DS que usam o termo não servem de modelo.

---
name: templates-de-marca
description: Cria peças e templates no padrão de marca da Group Link One, Dataoris, Sonarprint ou Utilities — apresentações (PowerPoint/slides), documentos (Word/PDF), posts e carrosséis para redes sociais, banners, anúncios, e-mails, assinatura de e-mail, one-pagers e cartões. Use sempre que alguém pedir para criar, montar, diagramar ou padronizar qualquer material com a marca de uma dessas empresas, ou pedir "um template", "um modelo" ou "no padrão da marca", mesmo sem citar o brandbook.
---

# Templates de marca

> Os caminhos citados nesta skill ficam na pasta do plugin (`${CLAUDE_PLUGIN_ROOT}`). Antes de começar, leia `${CLAUDE_PLUGIN_ROOT}/.claude/rules/nao-inventar.md` e `${CLAUDE_PLUGIN_ROOT}/.claude/rules/hierarquia-de-autoridade.md`.

Produz qualquer material no padrão oficial da marca. As regras de marca **não** ficam aqui: elas vêm dos documentos oficiais do repositório. Esta skill diz como aplicá-las.

## 1. Entender o pedido
Confirme antes de criar:
- **Marca:** group-link-one, dataoris, sonarprint ou utilities. Utilities usa a marca e os documentos de `group-link-one`. Se não estiver claro, pergunte.
- **Formato:** apresentação, documento, post, carrossel, story, banner, anúncio, e-mail, assinatura, one-pager ou outro. Especificações técnicas em `${CLAUDE_SKILL_DIR}/formatos.md`.
- **Conteúdo:** o texto vem do usuário ou de documentos do repositório. Não invente números, clientes, cases ou dados de produto.

## 2. Carregar a marca
Leia, nesta ordem:
1. `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/brands/<marca>/identidade-visual.md` (paleta, fontes, logo, tamanho mínimo, usos proibidos)
2. `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/brands/<marca>/plataforma-de-marca.md` (slogan, tom de voz)
3. `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/rules/arquitetura-de-marcas.md` (assinatura "Uma empresa Group Link One", mistura de marcas)
4. A regra do formato, quando existir (ex.: `${CLAUDE_PLUGIN_ROOT}/departments/marketing/art-design/rules/padrao-de-apresentacoes.md`)

**Estilo:** o design system da marca (`${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/brands/<marca>/design-system.md`; para Utilities, o da Group Link One) prevalece sobre qualquer outra definição de paleta, fonte ou estilo daquela marca. Leia-o também.

Se o documento da marca estiver com `[PREENCHER]` em algo de que a peça precisa (ex.: Dataoris ou Sonarprint), pare e avise. Não complete com suposições.

## 3. Pegar os ativos oficiais
- Template oficial: `${CLAUDE_PLUGIN_ROOT}/resources/presentations/<marca>/` (Utilities usa o da Group Link One). Há um arquivo por idioma: `-pt-br.pptx` ou `-en.pptx`; escolha pelo idioma da peça (pergunte se não estiver claro). Parta dele e não recrie o layout.
- Logo: `${CLAUDE_PLUGIN_ROOT}/resources/images/brands/<marca>/digital/<svg|png|pdf|ai>/` para telas (RGB) e `${CLAUDE_PLUGIN_ROOT}/resources/images/brands/<marca>/impressao/<pdf|ai|eps>/` para impressos (CMYK). Nomes no padrão `<marca>-logo-<versao>-<rgb|cmyk>.<ext>` (ex.: `group-link-one-logo-negativo-rgb.svg`). Se o arquivo não estiver lá, peça o arquivo oficial à equipe de Marketing da Group Link One.
- **Nunca** desenhe, redesenhe, vetorize ou escreva o logo como texto. Sem o arquivo oficial, deixe um espaço marcado "LOGO <MARCA>" e avise.

## 4. Montar a peça
- **Cores:** apenas HEX da paleta da marca. Uma cor de destaque por peça; o resto em tons de fundo e texto da mesma paleta. Contraste mínimo de texto 4.5:1 (WCAG AA). Teste antes de usar cores claras da paleta (ex.: verdes e azuis claros) sobre fundo branco.
- **Tipografia:** fonte de títulos da marca para títulos (H1–H3) e Figtree para corpo de texto, nos pesos do brandbook. Em arquivo que vai para outra pessoa (pptx/docx), avise que as fontes precisam estar instaladas (Space Grotesk, Figtree, Sora e Lexend estão no Google Fonts).
- **Logo:** respeite a área de proteção (`x`) e o tamanho mínimo da marca. Versão positiva sobre fundo claro, negativa sobre fundo escuro.
- **Assinatura:** peças de Dataoris e Sonarprint levam "Uma empresa Group Link One" no encerramento ou rodapé, quando houver espaço. Peças de Utilities já são da marca Group Link One e não levam essa assinatura.
- **Slogan:** use exatamente como no documento da marca, sem adaptar. Use a versão oficial do idioma da peça (tabela em `${CLAUDE_PLUGIN_ROOT}/departments/marketing/content-social-media/rules/linguagem-e-termos.md`); nunca traduza por conta própria.
- **Texto:** siga a diretriz de conteúdo da marca (`${CLAUDE_PLUGIN_ROOT}/departments/marketing/content-social-media/rules/diretriz-de-conteudo-<marca>.md`; Utilities usa a da Group Link One), com o processo de entrega dela. Para peças com muito texto, use a skill `redator-<marca>`.

Ferramenta por formato:
| Formato | Como gerar |
|---|---|
| Apresentação | Arquivo .pptx (use a skill de PowerPoint, se disponível) |
| Documento | .docx (skill de Word) ou PDF |
| Post, carrossel, story, banner, anúncio | HTML/SVG no tamanho exato do formato, exportável para PNG |
| E-mail e assinatura | HTML com estilos inline |

## 5. Conferir e entregar
Rode o `${CLAUDE_SKILL_DIR}/checklist.md` item por item antes de entregar. Na entrega:
- diga qual marca e quais documentos foram aplicados (caminhos dos arquivos);
- liste o que ficou pendente (logo não disponível, campo `[PREENCHER]`, fonte não instalada);
- lembre que a peça é rascunho até aprovação do responsável de Branding / Arte & Design.

Novos templates oficiais são publicados pela equipe de Marketing da Group Link One.

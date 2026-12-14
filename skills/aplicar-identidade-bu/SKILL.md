---
name: aplicar-identidade-bu
description: Aplica a identidade de marca correta (logo, cores, tipografia, tom de voz, termos) da Group Link One, Utilities, Sonarprint ou Dataoris ao criar ou revisar qualquer peça — post, anúncio, e-mail, texto, roteiro de vídeo, apresentação, banner ou página. Use sempre que for produzir material com a marca de qualquer uma delas.
---

# Aplicar a identidade da BU

> Os caminhos citados nesta skill ficam na pasta do plugin (`${CLAUDE_PLUGIN_ROOT}`). Antes de começar, leia `${CLAUDE_PLUGIN_ROOT}/.claude/rules/nao-inventar.md` e `${CLAUDE_PLUGIN_ROOT}/.claude/rules/hierarquia-de-autoridade.md`.

1. Defina a BU. Se o material for do grupo como um todo, use `group-link-one` e confira a arquitetura de marcas em `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/`. Utilities usa a marca e os documentos de `group-link-one`. O `design-system.md` de cada marca (GL One DS, Sonarprint DS, Dataoris DS) prevalece sobre qualquer outra definição de estilo daquela marca, em interfaces e em peças de marca.
2. Leia, nesta ordem:
   - `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/brands/<bu>/plataforma-de-marca.md` (posicionamento, tom de voz)
   - `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/brands/<bu>/identidade-visual.md` (logo, paleta, tipografia)
   - `${CLAUDE_PLUGIN_ROOT}/departments/marketing/branding/brands/<bu>/design-system.md`, quando existir (Group Link One, Sonarprint e Dataoris)
   - `${CLAUDE_PLUGIN_ROOT}/departments/marketing/content-social-media/rules/diretriz-de-conteudo-<bu>.md` (regra principal de texto; Utilities usa a da Group Link One)
   - `${CLAUDE_PLUGIN_ROOT}/departments/marketing/content-social-media/rules/linguagem-e-termos.md`
   - a regra da subárea da peça (ex.: `art-design/rules/padrao-de-apresentacoes.md`)
3. Arquivos oficiais (logos, templates) ficam em `${CLAUDE_PLUGIN_ROOT}/resources/`. Use só esses; nunca recrie logo.
4. Campos `[PREENCHER]`: avise que a informação falta antes de entregar.
5. Ao entregar, liste quais regras aplicou e de quais arquivos.

Para criar uma peça ou template do zero (apresentação, post, banner, documento), use a skill `templates-de-marca`. Para escrever ou revisar texto, use a skill `redator-<marca>`.

---
name: consultar-knowledge-hub
description: Encontra e aplica o conhecimento oficial do GL One Brand Kit — regras de marca, identidade visual, tom de voz, produtos e linguagem da Group Link One, Utilities, Sonarprint e Dataoris. Use sempre que uma pergunta ou tarefa depender de como a empresa ou uma BU faz algo, mesmo que o usuário não cite o repositório.
---

# Consultar o Knowledge Hub

> Os caminhos citados nesta skill ficam na pasta do plugin (`${CLAUDE_PLUGIN_ROOT}`). Antes de começar, leia `${CLAUDE_PLUGIN_ROOT}/.claude/rules/nao-inventar.md` e `${CLAUDE_PLUGIN_ROOT}/.claude/rules/hierarquia-de-autoridade.md`.

1. Identifique a BU e a subárea do pedido. Se a BU não estiver clara, pergunte.
2. Abra `${CLAUDE_PLUGIN_ROOT}/knowledge/indexes/catalog.json` e filtre por `business_units`, `subarea` e `title`.
3. Leia os documentos encontrados. Respeite a hierarquia de `${CLAUDE_PLUGIN_ROOT}/.claude/rules/hierarquia-de-autoridade.md`.
4. Responda citando o caminho de cada arquivo usado.
5. Se algo estiver `[PREENCHER]`, ausente ou só em `draft`, diga isso claramente.
6. Se achar conflito entre documentos, mostre os dois e peça decisão humana.

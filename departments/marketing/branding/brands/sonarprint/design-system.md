---
id: brand-sonarprint-design-system
title: Design system — Sonarprint DS
type: brand
classification: MANDATORY
status: in_review
department: marketing
subarea: branding
business_units: [sonarprint]
owner: "@MktGroupLinkOne"
version: 0.2.0
updated: 2026-12-14
source: Equipe de Marketing Group Link One (fontes internas)
---

# Design system — Sonarprint DS

> Fonte: Sonarprint DS, construído a partir do Brand Book Sonarprint V001 (versão 2026.001, Brand Management • Marketing). Em caso de divergência com este resumo, vale o design system. O artefato hoje é visível apenas ao proprietário; para outros colaboradores o acesso precisa ser compartilhado.

## O que é
Sistema visual da Sonarprint: tokens (cores, tipografia, espaçamento, raios, tamanhos), fundamentos visuais e regras de logotipo, com temas claro e escuro. Não tem biblioteca de componentes de interface; é a codificação do brand book para peças, apresentações e materiais. O brand book não define sistema de ícones: o único ícone oficial é o símbolo da marca.

## Relação com o brandbook e precedência
**Ao tratar da Sonarprint, o Sonarprint DS prevalece sobre qualquer outra definição de estilo de Branding** (paleta, tipografia, espaçamento, raios, composição, imagens). Onde ele é omisso, valem os demais documentos.

Hoje paleta, famílias tipográficas, tamanhos mínimos e usos inaceitáveis do Sonarprint DS **coincidem** com [identidade-visual](identidade-visual.md); não há conflito de valores. O Sonarprint DS acrescenta papéis semânticos de cor, escala tipográfica, espaçamento, raios e fundamentos visuais.

## Cores
Paleta oficial:

| Token | Nome | HEX | CMYK |
|---|---|---|---|
| `verde-petroleo` | Verde Petróleo | `#00A799` | 80, 10, 50, 0 |
| `verde` | Verde | `#66FF99` | 50, 0, 60, 0 |
| `azul-claro` | Azul Claro | `#00FFFF` | 50, 0, 15, 0 |
| `azul-marinho` | Azul Marinho | `#003366` | 100, 85, 35, 35 |
| `laranja` | Laranja | `#FF6033` | 0, 75, 85, 0 |

Cores de apoio (medidas nas páginas do brand book, **fora da paleta oficial**): `indigo-titulo` `#000066`, `azul-indice` `#04AAC1`, `noite` `#011A34`, `tint-ciano` `#B7FFFF`, `tint-ciano-forte` `#7DFFFF`, `tint-gelo` `#E5F6F9`, `texto-cinza` `#404040`.

Tokens do gradiente do símbolo (`simbolo-*`): só existem dentro do logotipo. Não use fora dele e não recrie o gradiente.

Papéis semânticos (trocam entre tema claro e escuro): `surface` (branco / `noite`), `surface-tint` (`tint-gelo` / `azul-marinho`), `ink` (`indigo-titulo` / branco), `ink-body` (`texto-cinza` / `tint-gelo`), `ink-brand` (`azul-marinho` / `verde`), `accent` (`verde-petroleo` / `verde`), `on-accent` (`noite`), `label` (`laranja`), `border`, `block-deep`.

Regras de uso:
- Monte telas com `surface` + `ink` (títulos) + `ink-body` (texto corrido).
- Use as cores da paleta em grandes campos sólidos (aberturas de seção, blocos, brindes), não como texto pequeno. `verde`, `azul-claro` e `laranja` não servem como texto sobre branco.
- Texto sobre `verde`, `azul-claro` e `tint-*`: `azul-marinho` ou `indigo-titulo`. Texto sobre `verde-petroleo` e `laranja`: `noite`, ou branco apenas em corpo de 24 px ou maior.
- O laranja como rótulo pequeno tem contraste 3,0:1 sobre branco. Em interfaces, use `label` apenas em 24 px ou mais, ou sobre `noite`.

## Tipografia
- **Lexend** (primária; impresso e digital): títulos, aberturas, rótulos e slogan. Regular (400) e Bold (700).
- **Figtree** (corpo; digital): Regular (400) e Bold (700).
- Hierarquia: `display`, `h1`, `h2`, `h3` em Lexend; `body-lg`, `body`, `body-strong`, `small` em Figtree; `eyebrow` e `slogan` em Lexend Bold, caixa-alta.
- Os tamanhos da escala (display 96 px, h1 48, h2 32, h3 24, eyebrow 13, slogan 15, body-lg 18, body 16) são **propostos** pelo Sonarprint DS. O brand book define famílias e pesos, não tamanhos.

## Espaçamento, raios e tamanhos
- Espaçamento: 4, 8, 16, 24, 40 e 72 px (`space-1` a `space-6`); margem de página `space-6` (72 px).
- Raios: `radius-sm` 6 px (amostras), `radius-md` 24 px (barras de cor, só no canto inferior direito), `radius-signature` 80 px.
- Tamanhos mínimos: logotipo horizontal 120 px de largura; ícone 36 px.

## Fundamentos visuais
- **Canto-assinatura:** fotos e painéis têm um único canto arredondado (`radius-signature`), geralmente o superior direito ou o inferior direito; os demais ficam retos.
- **Composição:** grade editorial com margem `space-6`, título à esquerda e conteúdo à direita; cabeçalho com um fio `border`.
- **Imagens:** texturas abstratas de fibras e ondas em verde, ciano e azul profundo (eco do sonar). Fotos de pessoas com o canto-assinatura.
- **Sem sombras, contornos ou gradientes** fora do símbolo.
- **Aberturas de seção:** fundo sólido de uma cor da paleta com a palavra em `display`.
- **Aplicações:** papelaria e brindes usam o símbolo ampliado e cortado pela borda, o wordmark em `azul-marinho` e o slogan em `verde` sobre `azul-marinho`.

## Logotipo
Use sempre os arquivos oficiais, nunca redesenhe o símbolo nem recomponha o wordmark. Os 7 arquivos SVG (RGB) estão no Brand DAM.
- **Positivo:** wordmark `azul-marinho` sobre `surface` claro, `tint-*` ou branco.
- **Negativo:** wordmark branco sobre `azul-marinho`, `noite` ou `indigo-titulo`.
- **Com slogan** (horizontal `-slogan-h` e vertical `-slogan-v`, positivo e negativo): slogan em `verde-petroleo` no positivo e branco no negativo. Slogan: "A impressão digital do comportamento", em caixa-alta quando acompanha o logotipo.
- **Ícone:** avatar, favicon e selos, quando o nome já aparece ou o espaço é quadrado. O gradiente é fixo e funciona em fundo claro e escuro.
- **Área de proteção:** margem `x` indicada na grade do brand book. Nenhum elemento entra nessa área.
- **Usos inaceitáveis:** ver [identidade-visual](identidade-visual.md#usos-inaceitáveis).

## Conteúdo e tom (conforme o Sonarprint DS)
- Português, voz institucional em primeira pessoa do plural.
- Frases curtas e afirmativas; termos técnicos com propósito (IoT, inteligência antifraude, assinatura espacial).
- **Sonarprint** com inicial maiúscula e em negrito no corpo do texto. O wordmark em minúsculas só existe como logotipo.
- Títulos em caixa de sentença; rótulos de seção em CAIXA-ALTA. Sem emoji.
- Assinatura: "Uma empresa Group Link One".

Precedência de linguagem: as palavras e construções bloqueadas pela ficha de Conteúdo & Redes Sociais prevalecem sobre este documento ([linguagem-e-termos](../../../content-social-media/rules/linguagem-e-termos.md#precedência)). A orientação "frases curtas e afirmativas" convive com o filtro anti-slop, que proíbe frases curtas empilhadas e construções de contraste; o conflito está registrado como pendência nesse arquivo.

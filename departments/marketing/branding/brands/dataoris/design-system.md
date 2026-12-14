---
id: brand-dataoris-design-system
title: Design system — Dataoris DS
type: brand
classification: MANDATORY
status: in_review
department: marketing
subarea: branding
business_units: [dataoris]
owner: "@MktGroupLinkOne"
version: 0.1.0
updated: 2026-12-14
source: Equipe de Marketing Group Link One (fontes internas)
---

# Design system — Dataoris DS

> Fonte: Dataoris DS, construído a partir do Brand Book Dataoris (versão 2026.001, Brand Management • Marketing). Em caso de divergência com este resumo, vale o design system. Confirme que o artefato está compartilhado com quem precisa abri-lo.

## O que é
Sistema visual da Dataoris: tokens (cores, tipografia, espaçamento, raios, tamanhos), fundamentos visuais e regras de logotipo, com temas claro e escuro. Não tem biblioteca de componentes de interface; é a codificação do brand book para peças, apresentações e materiais. O brand book não define sistema de ícones: o único ícone oficial é o símbolo "D" da marca.

## Precedência
**Ao tratar da Dataoris, o Dataoris DS prevalece sobre qualquer outra definição de estilo de Branding** (paleta, tipografia, espaçamento, raios, composição, imagens). Onde ele é omisso, valem os demais documentos. Hoje os valores do Dataoris DS coincidem com [identidade-visual](identidade-visual.md); o design system acrescenta papéis semânticos de cor, escala tipográfica, espaçamento, raios e fundamentos visuais.

## Essência
- **Nome:** Data + ori, do latim *orior* e *origo* (origem, fonte, nascimento). Ideia central: a "origem dos dados".
- **Slogan:** "Onde o mundo físico encontra o digital", em sentence case, Sora Bold, sob o logotipo.
- **Atributos a transmitir:** moderna, precisa, inovadora; tecnologia em estado puro, com linhas modernas e linguagem digital.

## Cores
Paleta oficial:

| Token | Nome | HEX | CMYK |
|---|---|---|---|
| `azul` | Azul Dataoris (cor principal) | `#4500FF` | 80, 80, 0, 0 |
| `verde` | Verde Dataoris (o "ponto de dado") | `#00FF66` | 60, 0, 95, 0 |
| `verde-claro` | Verde Claro Dataoris | `#99FF99` | 35, 0, 60, 0 |
| `azul-marinho` | Azul Marinho Dataoris | `#000066` | 100, 100, 20, 30 |
| `coral` | Coral Dataoris | `#FF6666` | 0, 75, 50, 0 |

Cores de apoio (medidas no brand book, **fora da paleta oficial**): `roxo-profundo` `#3300CC`, `lavanda` `#EBE4FF`, `linha-grafismo` `#99B7FF`, `texto-cinza` `#404040`, `texto-cinza-claro` `#7D7D7D`, `cabecalho-cinza` `#535353`.

Papéis semânticos (trocam entre tema claro e escuro): `surface` (branco / `azul-marinho`), `surface-tint` (`lavanda` / `roxo-profundo`), `ink` (`azul-marinho` / branco), `ink-body` (`texto-cinza` / `lavanda`), `ink-brand` (`azul` / `verde`), `accent` (`azul` / `verde`), `on-accent` (branco / `azul-marinho`), `label`, `quote-mark` (`verde`), `border`, `block-deep`.

Regras de uso:
- Monte telas com `surface` + `ink` (títulos) + `ink-body` (texto corrido).
- `verde` é sinal, aspas e destaque; nunca texto sobre branco.
- Cores da paleta em grandes campos sólidos (aberturas de seção, blocos, brindes). Texto sobre `verde`, `verde-claro` e `coral`: `azul-marinho`. Texto sobre `azul` e `azul-marinho`: branco ou `verde`.
- `texto-cinza-claro` (`#7D7D7D`) fica abaixo de 4,5:1 sobre branco; em interfaces use `texto-cinza`.

## Tipografia
- **Sora** (primária; impresso e digital): títulos, aberturas, rótulos, citações e slogan. Regular (400) e Bold (700).
- **Figtree** (corpo; digital): Regular (400) e Bold (700).
- Hierarquia: `display`, `h1`, `h2`, `quote`, `eyebrow`, `header` e `slogan` em Sora; `body-lg`, `body`, `body-strong`, `small` em Figtree.
- Os tamanhos da Sora foram medidos no brand book (display 128 px, h1 40, h2 24, quote 16, slogan 16, eyebrow 10, header 9). Os de Figtree são **propostos** (body-lg 18 px, body 16): o brand book define famílias e pesos, não tamanhos de corpo.

## Espaçamento, raios e tamanhos
- Espaçamento: 4, 8, 16, 24, 40 e 52 px (`space-1` a `space-6`); margem de página `space-6` (52 px).
- Raios: `radius-sm` 6 px (amostras e "ponto de dado"), `radius-md` 24 px (barras de cor, só no canto inferior direito), `radius-signature` 64 px.
- Tamanhos mínimos: logotipo 120 px de largura; ícone 36 px.

## Fundamentos visuais
- **Ponto de dado:** o pequeno quadrado verde de cantos suaves do logotipo é o elemento-assinatura. Pode reaparecer como marcador.
- **Canto-assinatura:** fotos e painéis têm um único canto arredondado (`radius-signature`), geralmente o superior direito.
- **Grafismos:** módulos quadrados com quartos de círculo, arcos concêntricos, linhas horizontais paralelas e círculos. Na capa, em `roxo-profundo`, branco e `verde` sobre `azul`; em fundo claro, traço `linha-grafismo` sobre `lavanda`. A matriz de pontos `azul` com rastros diagonais representa dados em movimento.
- **Composição:** grade editorial com margem `space-6`, título à esquerda, texto de apoio embaixo à esquerda e conteúdo à direita; cabeçalho com ícone e fio `border`.
- **Aberturas de seção:** fundo sólido de uma cor da paleta (`verde`, `coral`, `azul-marinho`, `lavanda`, `azul`) com a palavra em `display`.
- **Sem sombras, contornos ou gradientes.**
- **Aplicações:** papelaria, brindes (ecobags) e cartão de visita/crachá.

## Logotipo
Use sempre os arquivos oficiais, nunca redesenhe o wordmark nem reposicione o "ponto de dado". Arquivos em `resources/images/brands/dataoris/` (SVG, PNG).
- **Positivo:** wordmark `azul` com pontos `verde`, sobre branco ou `lavanda`.
- **Negativo:** wordmark branco com pontos `verde`, sobre `azul-marinho` ou `azul`.
- **Ícone** ("D" com o ponto verde): avatar, favicon, selos. Positivo em `azul`, negativo em branco.
- **Área de proteção:** margem `x` igual ao lado do ponto verde, livre em toda a volta.
- **Usos inaceitáveis:** ver [identidade-visual](identidade-visual.md#usos-inaceitáveis).
- O Dataoris DS usa PNG extraídos do PDF e recomenda substituí-los pelos vetoriais oficiais. Os SVG oficiais já estão no repositório.

## Conteúdo e tom (conforme o Dataoris DS)
- **Claro. Assertivo. Visionário.** Sofisticação técnica com linguagem simples, moderna e inspiradora.
- Português, voz institucional em primeira pessoa do plural.
- **Dataoris** com inicial maiúscula e em negrito no corpo do texto; conceitos-chave (por exemplo, "origem dos dados") em `ink-brand`. O wordmark só existe como logotipo.
- Títulos em sentence case; rótulos de seção em CAIXA-ALTA. Citações abrem com aspas grandes em `quote-mark`. Sem emoji.
- Assinatura: "Uma empresa Group Link One".

Precedência de linguagem: as palavras e construções bloqueadas pela ficha de Conteúdo & Redes Sociais prevalecem sobre este documento ([linguagem-e-termos](../../../content-social-media/rules/linguagem-e-termos.md#precedência)).

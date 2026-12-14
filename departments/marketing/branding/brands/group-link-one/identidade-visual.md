---
id: brand-group-link-one-identidade-visual
title: Identidade visual — Group Link One
type: brand
classification: MANDATORY
status: in_review
department: marketing
subarea: branding
business_units: [group-link-one, utilities]
owner: "@MktGroupLinkOne"
version: 1.1.0
updated: 2026-12-09
source: Equipe de Marketing Group Link One (fontes internas)
---

# Identidade visual — Group Link One

> **O [GL One DS](design-system.md) prevalece sobre este documento** em paleta, tipografia e demais atributos de estilo. Este documento mantém o que o GL One DS não define: logo, área de proteção, tamanho mínimo, assinaturas e usos proibidos. Fonte desses itens: gl-one-brand-guidelines-2026.pdf.
>
> Vale também para a BU **Utilities**, que atende pela marca Group Link One (até segunda ordem).

Nunca recrie ou redesenhe o logo. Cópias locais (SVG, PNG, PDF, AI, EPS): `resources/images/brands/group-link-one/`.

## Logo
- **Versões:** positiva e negativa (`grouplinkone-pos`, `grouplinkone-neg`).
- **Ícones:** primário e secundário, cada um em positivo e negativo. Arquivos: `grouplinkone-icon-*` e `gl-one-icon-*`.
  - **Primário** (brandbook, p. 4): ícone azul com texto branco, em duas formas, "GL ONE" e "GROUP LINK ONE" em três linhas.
  - **Secundário** (brandbook, p. 5): as mesmas duas formas em fundo branco com texto azul, para uso sobre fundo azul.
- **Formatos:** digital (SVG, PNG, PDF, AI em RGB) e impressão (PDF, AI, EPS em CMYK). Use RGB em telas e CMYK em impressos.
- **Área de proteção:** medida `x` definida no grid do brandbook (página "Logotype specifications"). Nenhum elemento pode invadir essa área.
- **Tamanho mínimo:** 20 pixels de altura.
- **Assinaturas de marca** (brandbook, p. 9):
  - Group Link One • Solutions: GLSmartRetail, GLSmartCities, GLUtilities, GLTracker.
  - Group Link One • Products: GLWater, GLEnergy, GLStation, GLTag.

## Paleta (GL One DS)
Valores do GL One DS. Tokens completos (tints, estados, tema escuro) em [design-system](design-system.md) e no `tokens.json` do design system.

| Cor | Token | HEX | Uso |
|---|---|---|---|
| GL Blue | `gl-blue` | `#0033FF` | Ação: botões primários, links, navegação ativa, controles marcados |
| GL Navy | `gl-navy` | `#201F5D` | Superfícies escuras da marca (login, tooltips, toasts); texto branco |
| Branding Blue | `gl-blue-branding` | `#0066FF` | Azul do logotipo, marketing e gráficos; não é cor de ação |
| Old Blue | `gl-old-blue` | `#0099FF` | Água, informação, links no tema escuro |
| Purple | `gl-purple` | `#7523D7` | Iluminação pública, gráficos |
| Light Blue | `gl-light-blue` | `#00DCFF` | Destaques de gráficos e ilustrações; nunca texto |
| Light Green | `gl-light-green` | `#00FFAA` | Sucesso no tema escuro, gráficos; nunca texto sobre fundo claro |
| Orange | `gl-orange` | `#FF925B` | Gás, gráficos; use com rótulo escuro |
| Alert Green / Yellow / Red | `gl-green` / `gl-yellow` / `gl-red` | `#00893C` / `#E4A700` / `#E12C57` | Sucesso, aviso, perigo |
| Neutros | `gl-neutral-900` a `-100` | `#313337`, `#58616A`, `#888E9E`, `#B2BDC5`, `#E2E8EF`, `#F5F8F9` | Texto, bordas e fundos |

Valores CMYK não constam no GL One DS. Para impressos, o brandbook traz CMYK apenas para as cores que ele define (ver o PDF); para as demais: [PREENCHER].

Valores do brandbook 2026 substituídos pelo GL One DS: `#0066FF` como azul de ação, `#333366` e `#FF9966` (tabela em [design-system](design-system.md#valores-do-brandbook-substituídos-pelo-gl-one-ds)).

## Tipografia
| Fonte | Uso | Pesos no brandbook | Link |
|---|---|---|---|
| **Space Grotesk** | Impresso e digital (títulos) | Light, Regular, SemiBold | https://fonts.google.com/specimen/Space+Grotesk |
| **Figtree** | Somente digital (texto) | Regular, SemiBold | https://fonts.google.com/specimen/Figtree |
| **Consolas** | IDs, seriais e código (GL One DS) | — | — |

A escala tipográfica (tamanhos, pesos, altura de linha, espaçamento entre letras) é a do GL One DS, em [design-system](design-system.md).

Fallback quando a fonte não estiver instalada: [PREENCHER — sugestão técnica: Arial/Helvetica, a ser aprovada]. O design system usa `-apple-system`, "Segoe UI" e `system-ui` como fallback nas interfaces.

## Site
www.grouplinkone.com

## Nunca fazer
- Alterar cores, proporções ou espaçamentos do logo; distorcer, girar, aplicar sombra, contorno ou efeitos.
- Usar cores fora da paleta.
- Usar o logo abaixo de 20 px de altura ou invadir a área de proteção.

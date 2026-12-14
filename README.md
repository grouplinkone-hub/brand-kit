# GL One Brand Kit

Padrões oficiais de marca da **Group Link One** e das BUs **Utilities**, **Sonarprint** e **Dataoris**, prontos para usar com o Claude Code: identidade visual, design systems, diretrizes de conteúdo e agentes de texto, linguagem e termos, logotipos e templates de apresentação.

Este repositório é gerado a partir do repositório interno de Marketing da Group Link One. Correções e sugestões: fale com a equipe de Marketing.

## Como usar

Você precisa do [Git](https://git-scm.com/downloads) e do [Claude Code](https://claude.com/claude-code) instalados.

```
git clone https://github.com/grouplinkone-hub/brand-kit.git
cd brand-kit
claude
```

Dentro da pasta, o Claude Code carrega o `CLAUDE.md`, as regras de `.claude/rules/` e as skills de `.claude/skills/`. Exemplos de pedido:

- "Quais são as cores oficiais da Sonarprint?"
- "Monta uma apresentação da Dataoris em inglês sobre o nosso posicionamento."
- "Faz um post de LinkedIn da Group Link One no padrão da marca."
- "Revisa este texto com as regras de linguagem da GL One."
- "Escreve uma legenda de LinkedIn da Sonarprint sobre account takeover."
- "Faz um carrossel da Dataoris sobre atribuição física para varejo."

Para pegar a versão mais recente: `git pull`.

Sem o Claude Code, os arquivos também podem ser baixados direto: botão **Code → Download ZIP** nesta página.

## Agentes de texto

Cada marca tem um agente de texto que escreve e revisa no padrão dela (posicionamento, termos proibidos, filtro anti-slop e processo de revisão):

| Marca | Skill no Claude Code | Diretriz |
|---|---|---|
| Group Link One e Utilities | `redator-group-link-one` | `departments/marketing/content-social-media/rules/diretriz-de-conteudo-group-link-one.md` |
| Sonarprint | `redator-sonarprint` | `departments/marketing/content-social-media/rules/diretriz-de-conteudo-sonarprint.md` |
| Dataoris | `redator-dataoris` | `departments/marketing/content-social-media/rules/diretriz-de-conteudo-dataoris.md` |

No Claude Code, basta pedir o texto citando a marca. No app ou no site do Claude, crie um Projeto, adicione o arquivo da diretriz da marca ao conhecimento do Projeto e use como instrução: "Siga a diretriz anexada para todo texto. Antes de entregar, faça o processo de entrega da diretriz."

Temas que envolvem SDK, Rede Colaborativa, privacidade, dados de usuários, cobertura ou aspectos jurídicos da Group Link One exigem a versão interna da diretriz e validação de Legal & Compliance.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `departments/marketing/branding/brands/<marca>/` | Plataforma de marca, identidade visual e design system de cada marca |
| `departments/marketing/branding/rules/` | Arquitetura de marcas (assinatura, convivência entre marcas) |
| `departments/marketing/art-design/rules/` | Padrão de apresentações |
| `resources/images/brands/<marca>/` | Logotipos oficiais: `digital/` (RGB: svg, png, pdf, ai) e `impressao/` (CMYK: pdf, ai, eps) |
| `resources/presentations/<marca>/` | Templates de apresentação .pptx em português e inglês |
| `knowledge/` | Visão do grupo, produtos e glossário |
| `departments/marketing/content-social-media/rules/` | Diretrizes de conteúdo por marca, grafia, slogans e termos proibidos |
| `.claude/` | Skills `redator-group-link-one`, `redator-sonarprint`, `redator-dataoris`, `templates-de-marca`, `aplicar-identidade-bu` e `consultar-knowledge-hub` |

Utilities usa a marca, os logotipos e os templates da Group Link One.

## Uso das marcas

Os logotipos, nomes e slogans são marcas da Group Link One e de suas empresas. Use-os apenas em materiais da Group Link One, Utilities, Sonarprint e Dataoris ou com autorização da equipe de Marketing, sempre sem alterar cores, proporções ou desenho.

Documentos marcados `status: draft` ainda estão em revisão interna. Campos `[PREENCHER]` são informações ainda não cadastradas.

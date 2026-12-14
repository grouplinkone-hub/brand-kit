# Hierarquia de autoridade

Quando duas fontes divergirem, vale a de nível mais alto:

1. Corporate Policies (`type: policy`, em `knowledge/corporate/`)
2. Department Business Rules (`type: business-rule`)
3. Operational Procedures (`type: procedure`)
4. Agent Instructions & Skills (`.claude/skills/`)
5. Drafts & Experimental (`status: draft` ou `classification: EXPERIMENTAL`)

- Agentes nunca substituem uma regra aprovada por interpretação própria.
- Documento `status: approved` vale sem ressalvas.
- Documento `status: in_review` vale como regra, mas ainda pode mudar: aplique e avise em uma linha que está em revisão.
- Documento `status: draft` é orientação provisória: avise o usuário quando usar um.
- Documento `deprecated` ou `archived` não deve ser usado, só citado como histórico.
- Encontrou conflito entre documentos? Não escolha sozinho: aponte os dois arquivos e peça decisão humana.

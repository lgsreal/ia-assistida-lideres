# Navegação
[< Anterior](03-copilot-codex-claude-code-antigravity.md) | [Índice](README.md) | [Próximo >](05-discussao-ai-drift-e-lock-in.md)

---


## Critérios de escolha: decisão ponderada, não ranking

Rankings de modelos e ferramentas envelhecem rapidamente. O líder precisa de um mecanismo repetível de avaliação, explícito sobre pesos e restrições. Uma matriz ponderada não elimina julgamento; ela torna o julgamento comparável e auditável.

### Critérios recomendados

| Critério | Pergunta de avaliação | Evidência esperada |
|---|---|---|
| Segurança e privacidade | Como prompts, código, logs e credenciais são tratados? | Documentação contratual, retenção, criptografia, exclusão de treinamento |
| Conformidade e LGPD | Há base legal, minimização e controle sobre dados pessoais? | DPA, papéis de operador/controlador, registros e configuração |
| Custo total | Qual o custo em adoção real, não apenas licença? | Assentos, consumo, treinamento, plataforma, suporte e tokens |
| Integração com stack | Funciona com linguagens, IDEs, repositórios, CI e monorepos? | Teste em codebase real, não demo |
| Governança e administração | Dá para aplicar política central e auditar uso? | SSO, logs, papéis, políticas, relatórios |
| Liberdade de modelo e lock-in | Há portabilidade de contexto, prompts, dados e fluxos? | Suporte a múltiplos modelos, exportação, APIs, arquivos abertos |
| Maturidade e suporte | O fornecedor sustenta operação enterprise? | SLA, roadmap, suporte, incidentes, documentação |
| Curva de adoção | O público-alvo consegue usar com segurança? | Piloto observado, tempo até valor, necessidade de treinamento |

### Exemplo preenchido — valores fictícios para discussão

Escala de notas: 1 fraco, 3 adequado, 5 excelente. O exemplo abaixo **não é uma recomendação de compra**; apenas demonstra o método.

| Critério | Peso | Ferramenta A | Ponderado A | Ferramenta B | Ponderado B | Antigravity | Ponderado Antigravity |
|---|---:|---:|---:|---:|---:|---:|---:|
| Segurança e privacidade | 25% | 4 | 1,00 | 3 | 0,75 | 3 | 0,75 |
| Conformidade/LGPD | 15% | 4 | 0,60 | 3 | 0,45 | 3 | 0,45 |
| Custo total | 15% | 3 | 0,45 | 4 | 0,60 | 5 | 0,75 |
| Integração com stack | 15% | 5 | 0,75 | 3 | 0,45 | 4 | 0,60 |
| Governança/admin | 10% | 4 | 0,40 | 3 | 0,30 | 3 | 0,30 |
| Liberdade de modelo/lock-in | 10% | 2 | 0,20 | 5 | 0,50 | 4 | 0,40 |
| Maturidade/suporte | 5% | 5 | 0,25 | 3 | 0,15 | 4 | 0,20 |
| Curva de adoção | 5% | 4 | 0,20 | 4 | 0,20 | 5 | 0,25 |
| **Total** | **100%** |  | **3,85** |  | **3,40** |  | **3,70** |

### Como facilitar a decisão

1. Defina **restrições eliminatórias** antes das notas. Exemplo: sem SSO ou sem exclusão de treinamento, a ferramenta não entra no piloto de produção.
2. Pese critérios conforme o contexto. Uma fintech regulada não deve usar os mesmos pesos de um hackathon interno.
3. Execute uma prova de conceito em tarefas reais e representativas: bug, feature pequena, refatoração, testes e revisão.
4. Registre incógnitas explicitamente. Nota baixa por falta de evidência não é igual a nota baixa confirmada.
5. Revise a matriz trimestralmente ou quando houver mudança relevante de fornecedor, preço, arquitetura ou política.

Use o artefato pronto em [templates/matriz-avaliacao-ferramentas.md](../../templates/matriz-avaliacao-ferramentas.md).

> **Para o líder:** transforme escolha de ferramenta em decisão arquitetural e de risco, com critérios, evidências e reversibilidade. Não terceirize a decisão para benchmarks de internet.

### Pergunta para discussão

Qual critério deveria ser eliminatório na sua organização — e quem tem autoridade para abrir exceção?


---

# Navegação
[< Anterior](03-copilot-codex-claude-code-antigravity.md) | [Índice](README.md) | [Próximo >](05-discussao-ai-drift-e-lock-in.md)

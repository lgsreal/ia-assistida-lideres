# Navegação
[Índice](README.md) | [Próximo >](02-prompt-e-contexto.md)

---


## Mapa do SDLC com IA

A promessa mais visível da IA é escrever código mais rápido. O ganho organizacional real aparece quando olhamos o **fluxo inteiro**: descoberta, especificação, implementação, verificação, revisão, entrega, operação e aprendizagem. Se o código é produzido duas vezes mais rápido, mas espera revisão por três dias, o sistema não ficou duas vezes mais rápido.

| Fase | Uso típico de IA | Ganho esperado | Risco típico | Controle mínimo |
|---|---|---|---|---|
| Requisitos | Transformar demanda em user story, critérios Given/When/Then e perguntas de clarificação | Menos ambiguidade e melhor preparação | Requisito fluente mas errado | Dono de negócio valida; aceite testável |
| Design/arquitetura | Comparar alternativas, trade-offs, ADRs e diagramas | Mais opções avaliadas rapidamente | Arquitetura genérica ou excessiva | Decisão humana registrada com contexto |
| Codificação | Gerar implementação, boilerplate e integrações | Menos fricção inicial | Código plausível, inseguro ou fora do padrão | Diff pequeno, testes e revisão |
| Testes | Criar casos de borda, testes de caracterização e massa de dados | Maior cobertura comportamental | Teste fraco ou ajustado para passar | Revisar intenção; mutation testing quando crítico |
| Documentação | README, docstrings, diagramas Mermaid e runbooks | Documentação mais presente e atualizada | Documentar comportamento que não existe | Documentação ligada ao código e revisada |
| Revisão | Resumo de PR, achados de segurança, padrões e testes faltantes | Triagem mais rápida e consistente | Ruído, falso positivo, prompt injection | Humano aprova; severidades claras |
| Deploy/operação | Scripts, análise de pipeline, runbooks e rollback | Menos trabalho operacional repetitivo | Comandos destrutivos e credenciais | Permissões mínimas, aprovação e auditoria |
| Troubleshooting | Ler stacktrace, correlacionar mudanças e gerar hipóteses | Diagnóstico inicial mais rápido | Hipótese confiante sem evidência | Reproduzir antes de corrigir; sanitizar dados |

### Onde a IA tende a gerar mais valor

1. **Trabalho de tradução:** negócio ↔ técnico, código ↔ explicação, erro ↔ hipótese.
2. **Trabalho repetitivo com padrão claro:** boilerplate, testes parametrizados, documentação, migrations.
3. **Trabalho de exploração:** alternativas de design, refatorações, investigação de logs.
4. **Trabalho de verificação:** casos de borda, inconsistências, violações de padrão.

### Onde o líder deve desconfiar de métricas locais

* Mais linhas de código não implicam mais valor.
* Menos tempo de implementação pode virar mais tempo de revisão.
* Mais testes gerados não implicam melhor detecção de defeitos.
* Mais documentação não implica documentação correta.

A pergunta correta é: **o tempo total da ideia ao valor confiável diminuiu?** Isso conecta IA a fluxo, qualidade e operação.

> **Para o líder:** não financie apenas licenças para digitar código mais rápido. Invista no fluxo inteiro — preparação de tarefas, contexto, testes, revisão e observabilidade — porque é nele que o ganho se converte em entrega.

### Pergunta para discussão

Em qual fase do SDLC sua organização tem o maior gargalo hoje, e a IA realmente ataca esse gargalo ou apenas o desloca?


---

# Navegação
[Índice](README.md) | [Próximo >](02-prompt-e-contexto.md)

# Navegação
[< Anterior](03-testes-automatizados.md) | [Índice](README.md) | [Próximo >](05-demo-ai-code-reviewer.md)

---


## Definition of Done com IA

Definition of Done (DoD) é o contrato de qualidade do time. Com IA, ele precisa responder a uma nova pergunta: **quando trabalho produzido ou acelerado por máquina está pronto para integrar ao sistema pelo qual humanos respondem?**

### Extensões essenciais da DoD

Para todo PR com código gerado ou significativamente assistido por IA:

* Foi revisado por humano que entende o código e consegue explicar as decisões.
* Testes novos ou alterados são significativos, passam e cobrem a mudança de comportamento.
* Pipeline está verde, incluindo testes, lint, type check, SAST e análise de dependências quando aplicável.
* Novas dependências foram verificadas quanto a existência, reputação, licença e necessidade.
* Não há segredos, tokens, dados pessoais ou informações internas indevidas.
* Documentação, diagramas e arquivos de contexto foram atualizados quando a mudança altera comportamento ou decisões.
* O uso relevante de IA está declarado no PR, junto com a verificação executada.
* Licença/IP foi avaliada quando há incorporação relevante de código externo ou restrições contratuais.

### Definition of Ready para tarefas delegadas a agentes

Delegar uma tarefa mal especificada a um agente é industrializar retrabalho. Uma tarefa está pronta para delegação quando contém:

| Campo | Pergunta |
|---|---|
| Objetivo | Que resultado observável deve existir ao final? |
| Critérios de aceite | Como saberemos que está correto? |
| Escopo e não escopo | O que o agente não deve tocar? |
| Contexto | Quais arquivos, ADRs, regras e comandos são relevantes? |
| Restrições | Dependências, estilo, compatibilidade, segurança e limite de mudança |
| Verificação | Quais comandos devem ser executados e evidenciados? |
| Risco | Qual criticidade e que aprovações adicionais são exigidas? |

### DoD em níveis por criticidade

| Nível | Exemplo de sistema | Exigências adicionais |
|---|---|---|
| Baixo | Protótipo interno descartável | Revisão leve, sem dados reais, escopo isolado |
| Médio | Sistema interno de negócio | DoD completa, pipeline verde, revisão humana e testes relevantes |
| Alto | Pagamentos, dados pessoais, regulação, operação crítica | Revisores qualificados, testes de segurança/regressão, aprovação adicional, trilha de auditoria, rollback e validação de IP/licença |

A autonomia permitida deve diminuir à medida que a criticidade aumenta. Em sistemas críticos, agentes podem ajudar na investigação ou preparação, mas a integração final exige evidência mais forte e responsáveis nomeados.

### Exemplo de declaração no PR

```text
Uso de IA: Antigravity/Claude Code/Copilot/Codex assistiu a implementação e geração inicial de testes.
Verificação humana: revisei o diff completo; executei pytest e validei os critérios de aceite X e Y.
Limitações: não executei teste de carga; cenário de concorrência permanece fora do escopo.
```

O objetivo não é burocratizar cada autocomplete. É criar rastreabilidade quando a IA participou de forma material do trabalho.

Use o artefato [definition-of-done-ia.md](../../templates/definition-of-done-ia.md) como ponto de partida.

> **Para o líder:** DoD é onde política vira comportamento. Se "humano entende", "testes significam algo" e "uso declarado" não estão no DoD, eles não existem na operação.

### Pergunta para discussão

Que item de DoD sua organização consideraria óbvio, mas que falharia hoje em uma auditoria de PRs gerados com IA?


---

# Navegação
[< Anterior](03-testes-automatizados.md) | [Índice](README.md) | [Próximo >](05-demo-ai-code-reviewer.md)

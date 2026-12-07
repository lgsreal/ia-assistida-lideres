# Navegação
[< Anterior](02-pilotos.md) | [Índice](README.md) | [Próximo >](04-accountability-e-governanca.md)

---


## Padronização: escala sem sufocar experimentação

Sem padronização, cada desenvolvedor inventa ferramenta, prompt, nível de autonomia e interpretação de risco. Com padronização excessiva, a organização perde aprendizado e adaptação. O objetivo é criar **trilhas seguras**: padrões fortes onde o risco é comum, exceções controladas onde o contexto é diferente.

### Componentes de padronização

1. **Ferramentas homologadas:** catálogo por categoria e criticidade, com responsável, configuração aprovada, dados permitidos e restrições.
2. **Política de exceção:** como solicitar nova ferramenta ou recurso, por quanto tempo, com que avaliação e quem decide.
3. **Arquivos de contexto compartilhados:** `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.agents/rules/*.md`, ADRs, padrões e comandos de verificação versionados.
4. **Biblioteca de prompts e playbooks:** exemplos curados para revisão, troubleshooting, testes, documentação e requisitos — com data, dono e observações de uso.
5. **Champions/guilda:** pessoas que ajudam times, coletam padrões e trazem feedback para plataforma/segurança.
6. **Enablement:** treinamento inicial, exercícios práticos, office hours e materiais por perfil.
7. **Combate à shadow AI:** não apenas proibição; oferecer alternativa aprovada suficientemente boa e canal rápido para necessidades reais.

### Shadow AI é sinal de demanda

Quando pessoas usam ferramentas não aprovadas, a primeira interpretação madura não é "indisciplina"; frequentemente é sinal de que a alternativa oficial é lenta, ruim ou inexistente. Ainda assim, risco de dados e IP precisa ser contido. A resposta combina:

* comunicação clara do que é proibido e por quê;
* opção aprovada fácil de obter;
* processo de exceção em dias, não meses;
* monitoramento proporcional e respeitoso;
* consequências previsíveis para uso indevido de dados sensíveis.

Regra explícita recomendada: contas pessoais e free tiers são permitidos para treinamento, estudo e código não sensível; são proibidos para código, documentação, logs, credenciais ou dados da organização, salvo quando a ferramenta correspondente estiver homologada sob contrato enterprise. Uma conta pessoal gratuita não vira corporativa porque o assunto é trabalho.

### Contexto compartilhado como infraestrutura

Um bom `AGENTS.md` resume layout, comandos, convenções e restrições. Arquivos complementares guardam decisões e regras de negócio. O líder deve tratar esses arquivos como infraestrutura: têm dono, revisão, teste de uso e atualização. Um arquivo de instrução obsoleto é pior que nenhum, porque ensina errado com autoridade.

O [template de AGENTS.md](../../templates/AGENTS.md) pode ser adaptado por repositório. Lembre-se de que cada ferramenta tem convenções: Copilot também usa `.github/copilot-instructions.md`; Claude Code tradicionalmente usa `CLAUDE.md`; Codex usa `AGENTS.md`; Antigravity usa `AGENTS.md`/`GEMINI.md` e `.agents/rules/*.md`. O objetivo não é multiplicar documentos contraditórios, mas apontar para uma fonte de verdade.

### Biblioteca de prompts: critérios de curadoria

Um prompt entra na biblioteca quando:

* resolve problema recorrente;
* inclui contexto, restrições e formato de saída;
* foi testado em pelo menos alguns casos reais;
* tem dono e data de revisão;
* documenta limitações e dados proibidos;
* referencia a política de uso quando há risco.

> **Para o líder:** padronize interfaces e trilhas seguras, não criatividade. A pergunta-chave é: qual é o caminho mais fácil de fazer a coisa certa?

### Pergunta para discussão

Hoje, é mais fácil para alguém do seu time usar uma ferramenta aprovada ou contornar a política com uma ferramenta pessoal?


---

# Navegação
[< Anterior](02-pilotos.md) | [Índice](README.md) | [Próximo >](04-accountability-e-governanca.md)

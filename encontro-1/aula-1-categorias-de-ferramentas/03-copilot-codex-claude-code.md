# Navegação
[< Anterior](02-mapa-de-categorias.md) | [Índice](README.md) | [Próximo >](04-criterios-de-escolha.md)

---


## Copilot, Codex e Claude Code: o que o líder precisa comparar

As três ferramentas citadas na ementa representam ecossistemas fortes, mas não são simplesmente três nomes intercambiáveis. A comparação útil considera superfícies, modelo de interação, contexto, integração, cobrança e governança. O mercado muda a cada trimestre; o processo de avaliação deve permanecer.

| Dimensão | GitHub Copilot | OpenAI Codex | Claude Code |
|---|---|---|---|
| Superfícies | IDE, GitHub.com, CLI, code review e agente em nuvem | CLI, desktop/web/mobile e tarefas em nuvem | Terminal, web/nuvem, desktop e GitHub Actions |
| Modelo de interação | Pair programming, chat, edição, revisão e delegação | Delegação de tarefas e trabalho agentico em ambiente preparado | Agente local/nuvem com leitura de repositório e execução de comandos |
| Instruções de projeto | `.github/copilot-instructions.md`; também `AGENTS.md` e outros arquivos em superfícies suportadas | `AGENTS.md` | `CLAUDE.md`; documentação atual também reconhece `AGENTS.md` |
| Integração forte | GitHub, IDEs populares, organizações GitHub | Fluxo de tarefas Codex, cloud environments e GitHub | Terminal, repositório, GitHub Actions e sessões de nuvem |
| Escolha de modelo | Depende do plano e superfície; normalmente há seleção entre modelos elegíveis | Ecossistema OpenAI/Codex, com variação por plano e superfície | Ecossistema Anthropic, com variação por plano e superfície |
| Cobrança | Combina assentos/licenças e possíveis limites ou consumo premium | Combina plano, uso e limites da plataforma | Combina plano, assentos e uso, conforme superfície |
| Governança a verificar | SSO, políticas por organização, logs, retenção, exclusão de treinamento e indenização de IP | Controles de workspace, ambiente, rede, credenciais, retenção e logs | Controles de organização, permissões, sessões cloud, retenção, logs e integrações |

Não use preços de tela ou modelos específicos como base estrutural da decisão: ambos mudam. Avalie o mecanismo de cobrança — assento, uso, limites e previsibilidade — e simule cenários de adoção.

### Pair programming versus delegação

* **Pair programming:** humano permanece no circuito a cada passo. Bom para aprendizagem, exploração e tarefas ambíguas. Produz ganho incremental, mas depende do comportamento individual.
* **Delegação:** humano define tarefa, contexto, limites e critérios de aceite; o agente executa e devolve resultado. Bom para tarefas pequenas, objetivas e verificáveis. Produz alavancagem maior, mas só funciona com boa especificação e revisão.

O ponto de atenção: delegação não elimina engenharia; desloca esforço para especificação, ambiente, verificação e integração. Um agente em nuvem executando sobre um repositório sem testes reproduzíveis terá pouca evidência de correção.

### Arquivos de instrução como interface organizacional

A documentação oficial confirma mecanismos distintos, mas convergentes:

* Copilot usa `.github/copilot-instructions.md` para instruções amplas de repositório e também aceita `AGENTS.md` em superfícies/agentes suportados.
* Codex lê `AGENTS.md` antes do trabalho e combina instruções globais, de repositório e de diretório.
* Claude Code usa `CLAUDE.md` como memória persistente e sua documentação também descreve leitura de `AGENTS.md`.

Para o líder, a consequência é importante: o arquivo de instruções não é detalhe de produtividade individual. É uma **interface operacional versionável** entre padrões da organização e agentes. O template [AGENTS.md](../../templates/AGENTS.md) serve como ponto de partida genérico.

### Quando cada opção tende a fazer mais sentido

* **Copilot:** quando a organização já vive no GitHub e quer adoção ampla em IDEs, governança central e integração com pull requests.
* **Codex:** quando o desenho desejado privilegia tarefas delegadas, ambientes preparados e execução em nuvem dentro do ecossistema OpenAI.
* **Claude Code:** quando o time valoriza trabalho agentico no terminal, investigação de repositório e integração com fluxo GitHub/Actions usando o ecossistema Anthropic.

Essas são tendências de encaixe, não regras. A melhor decisão pode envolver mais de uma ferramenta por perfil de usuário — ou uma padronização inicial seguida de exceções controladas.

### Checklist enterprise antes de comprar

1. SSO/SCIM, controles por organização e papéis administrativos.
2. Logs de auditoria e possibilidade de investigar uso indevido.
3. Política de retenção de prompts, código e dados; exclusão de treinamento.
4. Indenização ou proteção contratual relacionada a IP, quando aplicável.
5. Controle de modelos disponíveis, regiões de processamento e residência de dados.
6. Gerenciamento de custos, cotas, alertas e chargeback.
7. Integração com repositórios, CI, issue tracker, provedores de identidade e ferramentas de segurança.
8. Possibilidade de bloquear recursos por criticidade — por exemplo, impedir agentes autônomos em repositórios sensíveis.

> **Para o líder:** compare fluxos de trabalho e controles, não demonstrações. A pergunta-chave é: "que unidade de trabalho queremos delegar e que evidência exigiremos antes do merge?".

### Pergunta para discussão

Sua organização precisa primeiro de um copiloto para todos ou de agentes para poucos times maduros? Qual é o trade-off?


---

# Navegação
[< Anterior](02-mapa-de-categorias.md) | [Índice](README.md) | [Próximo >](04-criterios-de-escolha.md)

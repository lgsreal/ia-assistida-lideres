# Navegação
[< Anterior](02-mapa-de-categorias.md) | [Índice](README.md) | [Próximo >](04-criterios-de-escolha.md)

---

## Copilot, Codex, Claude Code e Antigravity: o que o líder precisa comparar

As quatro ferramentas representam ecossistemas fortes, mas não são nomes intercambiáveis. A comparação útil considera superfícies, modelo de interação, contexto, integração, cobrança e governança. O mercado muda a cada trimestre; o processo de avaliação deve permanecer.

| Dimensão | GitHub Copilot | OpenAI Codex | Claude Code | Google Antigravity |
|---|---|---|---|---|
| Superfícies | IDE, GitHub.com, CLI, code review e agente em nuvem | CLI, desktop/web/mobile e tarefas em nuvem | Terminal, web/nuvem, desktop e GitHub Actions | App desktop/web, IDE própria, extensões de IDE, CLI `agy` e SDK Python |
| Modelo de interação | Pair programming, chat, edição, revisão e delegação | Delegação de tarefas e trabalho agentico em ambiente preparado | Agente local/nuvem com leitura de repositório e execução de comandos | Agente com planejamento, subagentes, browser use, tarefas agendadas e artefatos de revisão |
| Instruções de projeto | `.github/copilot-instructions.md`; também `AGENTS.md` em superfícies suportadas | `AGENTS.md` | `CLAUDE.md`; também reconhece `AGENTS.md` | `AGENTS.md` ou `GEMINI.md`; `.agents/AGENTS.md`, `.agents/rules/*.md` e regras globais em `~/.gemini/` |
| Integração forte | GitHub, IDEs populares, organizações GitHub | Fluxo de tarefas Codex, cloud environments e GitHub | Terminal, repositório, GitHub Actions e sessões de nuvem | Google Cloud, Gemini Enterprise, ecossistema Google e múltiplas IDEs |
| Escolha de modelo | Depende de plano e superfície | Ecossistema OpenAI/Codex | Ecossistema Anthropic | Gemini 4 Hydrogen no free; mais modelos Gemini e terceiros em planos pagos |
| Cobrança | Assentos/licenças e possíveis limites ou consumo | Plano, uso e limites da plataforma | Plano, assentos e uso, conforme superfície | Free individual; assinaturas Google AI; Gemini Enterprise por assento ou consumo |
| Governança a verificar | SSO, políticas, logs, retenção, exclusão de treinamento, indenização de IP | Workspace, ambientes, rede, credenciais, retenção e logs | Organização, permissões, sessões cloud, retenção, logs e integrações | Google Cloud Terms, spend caps, controles administrativos, retenção, licenciamento por projeto e separação entre conta pessoal/enterprise |

Não use preços de tela ou modelos específicos como base estrutural da decisão: ambos mudam. Avalie o mecanismo de cobrança — assento, uso, cotas e previsibilidade — e simule cenários de adoção.

### Pair programming versus delegação

* **Pair programming:** humano permanece no circuito a cada passo. Bom para aprendizagem, exploração e tarefas ambíguas. Produz ganho incremental, mas depende do comportamento individual.
* **Delegação:** humano define tarefa, contexto, limites e critérios de aceite; o agente executa e devolve resultado. Bom para tarefas pequenas, objetivas e verificáveis. Produz alavancagem maior, mas só funciona com boa especificação e revisão.

No Antigravity, o comando `/plan`, o implementation plan, o walkthrough e screenshots são exemplos de artefatos que ajudam o humano a revisar intenção e evidência antes/depois da execução. Em qualquer ferramenta, delegação não elimina engenharia; desloca esforço para especificação, ambiente, verificação e integração.

### Arquivos de instrução como interface organizacional

A documentação oficial confirma mecanismos distintos, mas convergentes:

* Copilot usa `.github/copilot-instructions.md` para instruções amplas de repositório e também aceita `AGENTS.md` em superfícies/agentes suportados.
* Codex lê `AGENTS.md` antes do trabalho e combina instruções globais, de repositório e de diretório.
* Claude Code usa `CLAUDE.md` como memória persistente e sua documentação também descreve leitura de `AGENTS.md`.
* Antigravity lê `AGENTS.md` ou `GEMINI.md` na pasta do workspace e em pais até a raiz do repositório, além de `.agents/AGENTS.md`, `.agents/rules/*.md` e regras globais em `~/.gemini/`.

Para o líder, a consequência é importante: o arquivo de instruções não é detalhe de produtividade individual. É uma **interface operacional versionável** entre padrões da organização e agentes. O fato de várias ferramentas convergirem para `AGENTS.md` reforça sua utilidade como fonte única de verdade. O template [AGENTS.md](../../templates/AGENTS.md) serve como ponto de partida genérico.

### Quando cada opção tende a fazer mais sentido

* **Copilot:** organização centrada no GitHub que quer adoção ampla em IDEs, governança central e integração com pull requests.
* **Codex:** desenho orientado a tarefas delegadas, ambientes preparados e execução em nuvem dentro do ecossistema OpenAI.
* **Claude Code:** times que valorizam trabalho agentico no terminal, investigação de repositório e integração com GitHub/Actions no ecossistema Anthropic.
* **Antigravity:** times que querem a plataforma Google — app, IDE, extensões, CLI e SDK — com agentes, planejamento, browser use e integração com Google Cloud/Gemini Enterprise; também é uma porta gratuita forte para aprendizado.

Essas são tendências de encaixe, não regras. A melhor decisão pode envolver mais de uma ferramenta por perfil de usuário — ou uma padronização inicial seguida de exceções controladas.

### Free tier: porta de entrada, não política corporativa

O plano gratuito do Antigravity é excelente para aprendizado, avaliação e laboratórios com código não sensível. Mas uma conta pessoal opera sob termos de consumidor e **sem controles administrativos da organização**. Usar esse tipo de conta com código ou dados da empresa, sem homologação, é shadow AI — mesmo que a ferramenta seja boa e gratuita.

O caminho corporativo deve ser a oferta enterprise equivalente: no caso do Google, Antigravity via Gemini Enterprise/Google Cloud, com termos, controles e limites administrados. O mesmo princípio vale para Copilot, Codex, Claude Code e qualquer outro fornecedor: free tier ajuda a aprender; contrato enterprise sustenta governança.

### Checklist enterprise antes de comprar

1. SSO/SCIM, controles por organização e papéis administrativos.
2. Logs de auditoria e possibilidade de investigar uso indevido.
3. Política de retenção de prompts, código e dados; exclusão de treinamento.
4. Indenização ou proteção contratual relacionada a IP, quando aplicável.
5. Controle de modelos disponíveis, regiões de processamento e residência de dados.
6. Gerenciamento de custos, cotas, alertas, spend caps e chargeback.
7. Integração com repositórios, CI, issue tracker, provedores de identidade e ferramentas de segurança.
8. Possibilidade de bloquear recursos por criticidade — por exemplo, impedir agentes autônomos em repositórios sensíveis.

> **Para o líder:** compare fluxos de trabalho, tipo de conta e controles, não demonstrações. A pergunta-chave é: "que unidade de trabalho queremos delegar, com qual contrato e que evidência exigiremos antes do merge?".

### Pergunta para discussão

Sua organização precisa primeiro de um copiloto para todos, de agentes para times maduros ou de uma plataforma gratuita para aprendizado controlado? Qual é o trade-off?

---

# Navegação
[< Anterior](02-mapa-de-categorias.md) | [Índice](README.md) | [Próximo >](04-criterios-de-escolha.md)

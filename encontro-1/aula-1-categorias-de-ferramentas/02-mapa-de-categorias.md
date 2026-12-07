# Navegação
[< Anterior](01-espectro-da-assistencia.md) | [Índice](README.md) | [Próximo >](03-copilot-codex-claude-code.md)

---


## Mapa de categorias de ferramentas

O mercado muda rápido; a taxonomia muda mais devagar. Para governar, o líder deve comparar **categorias de capacidade**, não logotipos. Uma mesma empresa pode usar várias categorias ao mesmo tempo, desde que saiba qual problema cada uma resolve.

### (a) Assistentes de chat

**Exemplos:** ChatGPT, Claude, Gemini, DeepSeek, Mistral/Le Chat, Amazon Q, Grok, Maritaca.

São a porta de entrada para explicação de código, brainstorming arquitetural, análise de logs, escrita de requisitos, rascunho de documentação e tradução entre linguagem de negócio e técnica. A Maritaca pode ser relevante no contexto brasileiro quando domínio regulatório e linguagem local importam.

**Quando faz sentido:** exploração, aprendizagem, decisões iniciais e ambientes onde não há integração com IDE.  
**Limite:** transferência manual de contexto; maior risco de colar dados sensíveis.

### (b) Assistentes e plugins de IDE

**Exemplos:** GitHub Copilot, JetBrains AI/Junie, Gemini Code Assist, Amazon Q Developer.

Ficam próximos ao código e ao fluxo diário: autocomplete, chat contextual, edição inline, explicação de seleção, testes e revisão. Costumam ser a primeira escala organizacional porque encontram o desenvolvedor onde ele já trabalha.

**Quando faz sentido:** adoção ampla, baixo atrito e necessidade de controles corporativos.  
**Limite:** podem otimizar o trabalho local sem melhorar o fluxo de entrega se revisão e testes forem fracos.

### (c) IDEs AI-first

**Exemplos:** Cursor, Windsurf, Antigravity.

São ambientes construídos ao redor da IA: edição multiarquivo, indexação de repositório, modos de planejamento e agentes integrados. Tendem a oferecer experiência mais fluida para usuários avançados.

**Quando faz sentido:** equipes maduras, protótipos, modernização e trabalho exploratório intenso.  
**Limite:** troca de IDE é mudança cultural e operacional; nem toda organização deve forçar uma ferramenta única.

### (d) Agentes de terminal/CLI

**Exemplos:** Claude Code, Codex CLI, Gemini CLI, Copilot CLI, Aider.

Operam no terminal e combinam leitura de repositório, edição, execução de comandos e feedback de testes. O Aider se diferencia por ser open source e trabalhar com vários provedores de modelo; Claude Code e Codex CLI trazem agentes integrados aos respectivos ecossistemas.

<img src="resources/claude_code.png" alt="Claude Code" width="48%"> <img src="resources/codex-cli.jpg" alt="Codex CLI" width="48%">

<img src="resources/gemini-cli.jpg" alt="Gemini CLI" width="32%"> <img src="resources/github-copilot-cli.jpg" alt="Copilot CLI" width="32%"> <img src="resources/aider.jpg" alt="Aider" width="32%">

**Quando faz sentido:** usuários técnicos, automação local, refatoração e investigação com feedback real.  
**Limite:** execução de comandos exige permissões claras e disciplina de ambiente.

### (e) Agentes em nuvem/assíncronos

**Exemplos:** Copilot coding agent, Codex cloud, Devin, Jules.

Recebem uma tarefa, executam em ambiente isolado ou controlado e devolvem diff, branch ou pull request. Mudam a unidade de trabalho: em vez de "ajudar a escrever uma linha", executam uma tarefa inteira.

**Quando faz sentido:** backlog bem especificado, tarefas pequenas e independentes, manutenção, testes, documentação e migrações mecânicas.  
**Limite:** exigem excelente Definition of Ready, ambientes reproduzíveis, credenciais controladas e revisão humana real.

### (f) Geradores de apps e protótipos

**Exemplos:** v0, Lovable, Bolt, Replit.

Geram interfaces, protótipos navegáveis e aplicações simples a partir de descrição. São úteis para validar ideias com negócio antes de comprometer engenharia.

**Quando faz sentido:** discovery, MVPs descartáveis, demonstrações e testes de usabilidade.  
**Limite:** protótipo não é arquitetura de produção; código gerado pode esconder dívidas de segurança, acessibilidade e operação.

### (g) Bots de revisão e qualidade

**Exemplos:** CodeRabbit, Qodo, Copilot code review, Snyk, SonarQube.

Atuam no PR, na pipeline ou na IDE para encontrar riscos, resumir mudanças, propor testes e aplicar padrões. Aprofundaremos na Aula 3; aqui basta reconhecer que revisão é uma categoria própria, não um detalhe.

### Tabela-resumo para decisão

| Categoria | Perfil de usuário | Autonomia típica | Principal ganho | Principal risco |
|---|---|---:|---|---|
| Chat | Qualquer líder/dev/PO | 0-1 | Entendimento e ideação | Contexto manual e dados sensíveis |
| Plugin de IDE | Desenvolvedor | 0-2 | Fluxo diário e adoção ampla | Velocidade local sem resultado sistêmico |
| IDE AI-first | Dev avançado | 1-2 | Edição multiarquivo integrada | Lock-in e mudança de ferramental |
| CLI/agente local | Dev técnico | 2 | Tarefas com feedback de terminal | Comandos e escopo |
| Agente em nuvem | Time/plataforma | 3 | Delegação de tarefas completas | PRs não compreendidos e credenciais |
| Gerador de app | Produto/negócio/dev | 2-3 | Prototipação rápida | Confundir protótipo com produção |
| Bot de revisão | Time/qualidade | 3-4 | Verificação contínua | Ruído, falso positivo e dependência |

> **Para o líder:** monte um portfólio por caso de uso e risco. Uma única ferramenta raramente cobre bem prototipação, desenvolvimento diário, revisão e delegação assíncrona.

### Pergunta para discussão

Se você pudesse financiar apenas duas categorias nos próximos seis meses, quais escolheria e por quê?


---

# Navegação
[< Anterior](01-espectro-da-assistencia.md) | [Índice](README.md) | [Próximo >](03-copilot-codex-claude-code.md)

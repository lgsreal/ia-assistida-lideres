# Navegação
[< Anterior](01-espectro-da-assistencia.md) | [Índice](README.md) | [Próximo >](03-copilot-codex-claude-code-antigravity.md)

---

## Mapa de categorias de ferramentas

O mercado muda rápido; a taxonomia muda mais devagar. Para governar, o líder deve comparar **categorias de capacidade**, não logotipos. Uma mesma empresa pode usar várias categorias ao mesmo tempo, desde que saiba qual problema cada uma resolve e quais contas/contratos são permitidos.

### (a) Assistentes de chat

**Exemplos:** Gemini, ChatGPT, Claude, DeepSeek, Mistral/Le Chat, Amazon Q, Grok, Maritaca.

São a porta de entrada para explicação de código, brainstorming arquitetural, análise de logs, escrita de requisitos, rascunho de documentação e tradução entre linguagem de negócio e técnica. Uma conta Google pessoal gratuita já permite usar o Gemini no chat; a Maritaca pode ser relevante no contexto brasileiro quando domínio regulatório e linguagem local importam.

**Quando faz sentido:** exploração, aprendizagem, decisões iniciais e ambientes sem integração com IDE.
**Limite:** transferência manual de contexto; maior risco de colar dados sensíveis.

### (b) Assistentes e plugins de IDE

**Exemplos:** GitHub Copilot, extensões do Google Antigravity, JetBrains AI/Junie, Gemini Code Assist Standard/Enterprise, Amazon Q Developer.

Ficam próximos ao código e ao fluxo diário: autocomplete, chat contextual, edição inline, explicação de seleção, testes e revisão. As extensões do Antigravity atendem VS Code, Visual Studio, JetBrains, Eclipse, Android Studio, Zed e Xcode. Gemini Code Assist continua existindo como produto gerenciado via Google Cloud nas edições Standard/Enterprise; para contas individuais, a estratégia do Google migrou para a família Antigravity.

**Quando faz sentido:** adoção ampla, baixo atrito e necessidade de controles corporativos.  
**Limite:** podem otimizar trabalho local sem melhorar o fluxo de entrega se revisão e testes forem fracos.

### (c) IDEs e plataformas AI-first

**Exemplos:** Google Antigravity, Cursor, Windsurf.

São ambientes construídos ao redor da IA: edição multiarquivo, indexação de repositório, modos de planejamento e agentes integrados. O Antigravity hoje é uma **plataforma**, não apenas uma IDE: inclui Antigravity App para desktop e web, Antigravity IDE, extensões para IDEs, Antigravity CLI (`agy`) e SDK Python. Também oferece subagentes, browser use, tarefas agendadas, artefatos de revisão e, em planos pagos elegíveis, Remote Agents.

**Quando faz sentido:** equipes maduras, prototipação, modernização e trabalho exploratório intenso.
**Limite:** troca de IDE ou plataforma é mudança cultural e operacional; free tier individual não é governança corporativa.

### (d) Agentes de terminal/CLI

**Exemplos:** Claude Code, Codex CLI, Antigravity CLI (`agy`), Copilot CLI, Aider.

Operam no terminal e combinam leitura de repositório, edição, execução de comandos e feedback de testes. O Antigravity CLI é o sucessor do Gemini CLI para uso individual desde junho de 2026 e mantém compatibilidade com `GEMINI.md` e `AGENTS.md`. O Gemini CLI segue open source e atende cenários com licenças Code Assist Standard/Enterprise ou chaves pagas de API.

<img src="resources/claude_code.png" alt="Claude Code" width="48%"> <img src="resources/codex-cli.jpg" alt="Codex CLI" width="48%">

<img src="resources/gemini-cli.jpg" alt="Gemini CLI (antecessor do Antigravity CLI)" width="32%"> <img src="resources/github-copilot-cli.jpg" alt="Copilot CLI" width="32%"> <img src="resources/aider.jpg" alt="Aider" width="32%">

*Imagem histórica: Gemini CLI, antecessor do Antigravity CLI para uso individual.*

**Quando faz sentido:** usuários técnicos, automação local, refatoração e investigação com feedback real.  
**Limite:** execução de comandos exige permissões claras e disciplina de ambiente.

### (e) Agentes em nuvem/assíncronos

**Exemplos:** Jules, Copilot coding agent, Codex cloud, Devin, Antigravity Remote Agents.

Recebem uma tarefa, executam em ambiente isolado ou controlado e devolvem diff, branch ou pull request. Jules trabalha sobre repositórios GitHub e possui plano gratuito com limites próprios. Antigravity Remote Agents executam sessões em ambiente Google gerenciado, mas a documentação atual restringe o recurso a assinantes Google AI Pro/Ultra com conta pessoal; não está disponível no plano gratuito.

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
| IDE/plataforma AI-first | Dev avançado | 1-3 | Edição e agentes integrados | Lock-in e confusão entre free/corporativo |
| CLI/agente local | Dev técnico | 2 | Tarefas com feedback de terminal | Comandos e escopo |
| Agente em nuvem | Time/plataforma | 3 | Delegação de tarefas completas | PRs não compreendidos e credenciais |
| Gerador de app | Produto/negócio/dev | 2-3 | Prototipação rápida | Confundir protótipo com produção |
| Bot de revisão | Time/qualidade | 3-4 | Verificação contínua | Ruído, falso positivo e dependência |

> **Para o líder:** monte um portfólio por caso de uso, risco e tipo de conta. Free tiers são excelentes para aprendizado, mas a decisão corporativa precisa olhar para o contrato enterprise e seus controles.

### Pergunta para discussão

Se você pudesse financiar apenas duas categorias nos próximos seis meses, quais escolheria — e o free tier de alguma ferramenta mudaria sua decisão corporativa ou apenas seu experimento inicial?

---

# Navegação
[< Anterior](01-espectro-da-assistencia.md) | [Índice](README.md) | [Próximo >](03-copilot-codex-claude-code-antigravity.md)

# Navegação
[< Anterior](01-mapa-do-sdlc-com-ia.md) | [Índice](README.md) | [Próximo >](03-geracao-de-codigo.md)

---


## Prompt e contexto: a matéria-prima da IA

> **A regra de ouro:** a qualidade da saída é diretamente proporcional à qualidade do contexto, não ao tamanho do prompt.

Prompt engineering é a habilidade individual de formular uma interação. **Context engineering** é a disciplina organizacional de tornar informação relevante disponível, versionada, atualizada e consumível por ferramentas de IA. Para líderes, a segunda é mais importante que a primeira: prompts individuais não escalam se cada pessoa reinventar o contexto.

### Técnicas essenciais de prompting

| Técnica | O que é | Quando usar | Exemplo curto |
|---|---|---|---|
| Zero-shot | Pedido sem exemplos | Tarefas comuns e baixo risco | "Explique este stacktrace em português." |
| Few-shot | Exemplos de entrada/saída calibram estilo | Padrões internos e formatos específicos | Mostrar um caso de teste e pedir outro no mesmo formato |
| Chain-of-Thought | Pedir análise em passos antes da solução | Lógica complexa, arquitetura e depuração | "Primeiro identifique responsabilidades; depois proponha refatoração." |
| Iterativo/autocrítica | Gerar, criticar, revisar | Segurança, qualidade e decisões importantes | "Agora atue como auditor e encontre falhas na sua solução." |

Em modelos modernos, nem sempre é necessário pedir literalmente uma cadeia de raciocínio interna. O princípio permanece: estruture a análise em etapas e exija evidências antes da conclusão.

### Padrões úteis

* **Persona:** define papel e critérios. Exemplo: "Aja como um principal engineer focado em concorrência e revise este código buscando deadlocks." Use para calibrar perspectiva, não para substituir evidência.
* **Template:** impõe formato de saída. Exemplo: "Responda com: problemas detectados, evidência, severidade, correção proposta e teste necessário." Facilita revisão e comparação.
* **Âncora de contexto:** aponta arquivos ou decisões relevantes. Exemplo: "Baseado em `AGENTS.md`, no ADR de persistência e neste serviço, implemente a mudança." Reduz resposta genérica.

### Antipadrões

* **Wall of text:** requisitos misturados sem hierarquia. O fenômeno *Lost in the Middle* mostra que informações no meio de contextos longos podem ser mal recuperadas. Separe contexto, objetivo, restrições e formato.
* **Restrições ambíguas:** "faça limpo", "otimize", "use boas práticas". Substitua por regras observáveis: linguagem, bibliotecas proibidas, padrão de exceção, limite de diff e comandos de teste.
* **Yes-man:** perguntas indutivas como "este código está seguro, certo?" induzem concordância. Pergunte: "apresente evidências pró e contra a segurança deste código".
* **Dependência de zero-shot:** esperar estilo da empresa sem exemplos ou arquivos de padrão.
* **Vazamento em prompt:** colar segredos, dados pessoais ou logs não sanitizados. Em ferramentas corporativas, a política pode reduzir risco, mas não elimina a necessidade de minimização.

### Context engineering em três camadas

1. **Contexto global:** visão do produto, glossário, regras de negócio, restrições regulatórias.
2. **Contexto de engenharia:** ADRs, decisões de arquitetura, integrações, riscos operacionais, motivos das escolhas.
3. **Contexto de sintaxe:** convenções de código, versionamento, libs permitidas, comandos de build/test e estilo de PR.

Uma estrutura possível, inspirada no material base:

```text
.ai/
├── standards.md        # convenções e estilo
├── architecture.md     # ADRs e decisões de alto nível
├── tech-stack.md       # versões e bibliotecas permitidas
└── business-rules.md   # regras de negócio e domínio
```

Arquivos de instrução conectam esse conteúdo às ferramentas: `AGENTS.md` para Codex e diversos agentes, `CLAUDE.md` para Claude Code, `.github/copilot-instructions.md` para Copilot, e `AGENTS.md`/`GEMINI.md` para Antigravity — que também considera `.agents/AGENTS.md` e `.agents/rules/*.md`. O template [AGENTS.md](../../templates/AGENTS.md) mostra um formato genérico.

### Exemplo de prompt bem estruturado

```text
# Contexto
Sistema de pedidos em Python. Regras e convenções estão em AGENTS.md. O trecho relevante está abaixo.

# Objetivo
Implementar desconto VIP de 15%, limitado a R$ 500 por pedido. Cupom não acumula com VIP.

# Restrições
Não alterar a assinatura pública das funções. Não adicionar dependências. Manter compatibilidade com os testes existentes.

# Verificação exigida
Antes de finalizar, execute pytest e informe comandos, resultado e limitações da verificação.
```

> **Para o líder:** contexto é ativo da organização. Ele deve ser padronizado, versionado, revisado e medido pela redução de retrabalho — não tratado como truque individual de prompt.

### Pergunta para discussão

Que conhecimento crítico da sua organização existe apenas na cabeça de pessoas e deveria virar contexto versionado para humanos e agentes?


---

# Navegação
[< Anterior](01-mapa-do-sdlc-com-ia.md) | [Índice](README.md) | [Próximo >](03-geracao-de-codigo.md)

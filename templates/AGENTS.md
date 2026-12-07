# AGENTS.md — exemplo genérico de instruções para agentes

> Este é um modelo de referência. Em um repositório real, mantenha-o curto, verdadeiro e atualizado. Codex lê `AGENTS.md`; Claude Code tradicionalmente lê `CLAUDE.md`; Copilot usa `.github/copilot-instructions.md`, além de suportar instruções de agente em superfícies específicas; Antigravity lê `AGENTS.md`/`GEMINI.md`, `.agents/AGENTS.md` e `.agents/rules/*.md`. Quando necessário, faça esses arquivos apontarem para uma fonte de verdade comum em vez de duplicar regras.

## Visão do projeto

* Nome do sistema: `[preencher]`
* Propósito de negócio: `[preencher]`
* Usuários e restrições críticas: `[preencher]`
- Nunca invente regras de negócio. Se a regra não estiver no código, nos testes ou na documentação, declare incerteza e pergunte.

## Layout

| Diretório | Conteúdo |
|---|---|
| `src/` | Código de produção |
| `tests/` | Testes automatizados |
| `docs/` | Documentação e ADRs |
| `.ai/` | Padrões, arquitetura e regras de negócio |

## Stack

* Linguagem/versão: `[preencher]`
* Frameworks permitidos: `[preencher]`
* Bibliotecas proibidas ou que exigem aprovação: `[preencher]`

## Comandos

```bash
# instalar dependências
[preencher]

# executar testes
[preencher]

# lint/typecheck
[preencher]

# executar aplicação
[preencher]
```

Antes de finalizar qualquer alteração, execute os comandos relevantes e reporte resultado real. Se não puder executar, explique por quê.

## Convenções

* Faça mudanças pequenas e focadas.
* Mantenha compatibilidade pública, salvo instrução explícita.
* Prefira código claro a código sofisticado.
* Não adicione dependências sem justificar necessidade, licença e manutenção.
* Testes novos devem ter asserts significativos e nomes que expressem comportamento.
* Documentação deve refletir comportamento verificado, não inferência apresentada como fato.

## Proibido

* Commitar segredos, tokens ou dados pessoais reais.
* Executar comandos destrutivos sem confirmação humana explícita.
* Alterar migrations, infraestrutura crítica ou configurações de segurança fora do escopo.
* Desabilitar testes, linters ou verificações para fazer pipeline passar.
* Inventar URLs, estatísticas, dependências ou comportamento de APIs.

## Definition of Done resumida

* Diff revisável e dentro do escopo.
* Testes relevantes adicionados/alterados e executados.
* Lint/typecheck/pipeline local verde quando disponível.
* Sem segredos nem dados pessoais reais.
* Documentação e contexto atualizados quando comportamento muda.
* Resumo final com arquivos alterados, verificação executada e limitações.

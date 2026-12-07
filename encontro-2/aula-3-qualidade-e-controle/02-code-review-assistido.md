# Navegação
[< Anterior](01-velocidade-sem-controle.md) | [Índice](README.md) | [Próximo >](03-testes-automatizados.md)

---


## Code review assistido: contextual, mas não soberano

Code review evoluiu de leitura manual de diff para um sistema de verificação combinado: regras estáticas, análise de dependências, testes, IA contextual e julgamento humano. O objetivo não é substituir revisor; é reduzir ruído, aumentar consistência e liberar humanos para decisões que exigem contexto de negócio.

### SAST tradicional versus revisão contextual

O SAST tradicional aplica regras e padrões. Ele é essencial, determinístico e auditável, mas pode gerar ruído. Por exemplo, identifica uso de função perigosa mesmo quando o input é constante e controlado.

A revisão assistida por IA tenta entender intenção e fluxo: origem do dado, destino, sanitização, padrões do projeto e impacto da mudança. Isso ajuda na triagem e na explicação. Mas continua sendo probabilística: pode perder vulnerabilidade, inventar problema ou ser manipulada por prompt injection no código.

| Ferramenta | Papel típico | Observação para líderes |
|---|---|---|
| CodeRabbit | Resumo e comentários de PR em GitHub/GitLab | Útil para triagem e consistência; revisar ruído e custo |
| Qodo | Revisão, geração de testes e análise de PR | Avaliar integração com fluxo e qualidade dos testes sugeridos |
| Copilot code review | Revisão integrada ao ecossistema GitHub | Facilidade de adoção onde GitHub já é centro de gravidade |
| Snyk | Segurança, dependências e análise de código | Forte em SCA/vulnerabilidades; combinar com revisão humana |
| SonarQube | Qualidade e segurança no pipeline | Base de gates determinísticos; recursos de IA não eliminam regras |

### Framework de severidade

Sem classificação, revisão vira mural de opiniões. Um framework simples:

| Categoria | Descrição | Bloqueia merge? |
|---|---|---|
| **Bloqueante** | Erro de lógica, falha de segurança, perda de dados, quebra de contrato ou violação regulatória | Sim |
| **Recomendado** | Melhoria relevante de legibilidade, performance, teste ou aderência a padrões | Normalmente não, mas exige resposta |
| **Opcional** | Estilo, preferência local e nitpick de baixo impacto | Não |

Regra prática: achados automáticos bloqueantes ainda precisam ser compreendidos por alguém. O bot identifica; o humano decide ação e responsabilidade.

### Riscos específicos de código gerado por IA

1. **Dependências alucinadas e slopsquatting:** a IA pode sugerir pacote inexistente ou nome parecido com pacote legítimo. Um atacante pode publicar o pacote imaginado e capturar instalações.
2. **Segredos:** tokens de exemplo, chaves hardcoded, logs sensíveis e endpoints internos.
3. **Testes que não testam nada:** asserts fracos, mocks que reproduzem a implementação ou testes desabilitados.
4. **Código plausível mas errado:** especialmente em regras de negócio, concorrência, datas, arredondamento e segurança.
5. **PRs gigantes:** volume além da capacidade de revisão; a aprovação vira ritual.
6. **Violação de padrões:** bibliotecas proibidas, estrutura inconsistente, estilo divergente e licenças incompatíveis.
7. **Prompt injection:** comentários ou conteúdo do repositório tentam manipular o revisor automático para ignorar achados.

### Regras mínimas de revisão com IA

* O humano que aprova é responsável pelo merge; nenhum bot é aprovador final.
* PRs devem ter tamanho máximo compatível com revisão efetiva — definido pelo time e monitorado.
* O autor precisa conseguir explicar o código, inclusive se gerado por agente.
* O PR deve declarar uso relevante de IA e como foi verificado.
* Novas dependências exigem verificação de existência, reputação, licença e necessidade.
* Testes novos precisam ter intenção legível e asserts significativos.
* O revisor automático deve receber contexto de padrões do time; caso contrário, fará comentários genéricos.

### O segredo continua sendo contexto

Uma revisão sênior não é só "ache bug". É comparar o diff com as decisões do projeto. Ferramentas que leem `AGENTS.md`, `.github/copilot-instructions.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/*.md`, ADRs e convenções tendem a produzir feedback mais útil. Mesmo assim, instruções não impõem comportamento: regras críticas devem também existir em testes, linters e pipeline.

Use o [checklist de code review com IA](../../templates/checklist-code-review-ia.md) como base operacional.

> **Para o líder:** use bots como triagem e amplificador de consistência, nunca como transferência de accountability. O critério de saúde é: o revisor humano entende o que está aprovando?

### Pergunta para discussão

Qual deveria ser o tamanho máximo de um PR no seu time quando parte relevante do código foi gerada por IA — e como você faria cumprir esse limite sem virar polícia de linha?


---

# Navegação
[< Anterior](01-velocidade-sem-controle.md) | [Índice](README.md) | [Próximo >](03-testes-automatizados.md)

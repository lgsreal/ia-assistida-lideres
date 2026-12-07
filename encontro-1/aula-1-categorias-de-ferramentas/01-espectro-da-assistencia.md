# Navegação
[Índice](README.md) | [Próximo >](02-mapa-de-categorias.md)

---


## O espectro da assistência

A pergunta gerencial correta não é "vamos usar IA?", mas **quanta autonomia estamos dispostos a delegar, para quais tipos de trabalho e com quais controles**. As ferramentas de IA para desenvolvimento formam um espectro: quanto maior a autonomia, maior o potencial de alavancagem — e maior a necessidade de contexto, verificação, rastreabilidade e responsabilidade humana.

### Autocomplete

Sugestões em tempo real baseadas no contexto imediato. Baixa latência, foco em sintaxe e continuação provável do trecho. É o nível mais próximo da digitação.

<img src="https://raw.githubusercontent.com/lgsreal/ai-driven-dev/main/Aula_1/resources/autocomplete.gif" alt="Autocomplete com IA" width="80%">

**Valor típico:** reduzir digitação repetitiva e boilerplate. **Risco típico:** aceitação acrítica de código plausível.

### Chat

Interface conversacional para explicar código, explorar alternativas, gerar snippets, revisar decisões e aprender uma tecnologia. O usuário copia contexto ou anexa arquivos.

<img src="https://raw.githubusercontent.com/lgsreal/ai-driven-dev/main/Aula_1/resources/chat.gif" alt="Chat com IA" width="50%">

**Valor típico:** acelerar entendimento e iteração de ideias. **Risco típico:** contexto incompleto, vazamento de dados e respostas confiantes sem evidência.

### Inline Edit

Modificação direta no arquivo aberto, guiada por instrução em linguagem natural. Excelente para refatorações pontuais, renomeação consistente, testes e documentação.

<img src="https://raw.githubusercontent.com/lgsreal/ai-driven-dev/main/Aula_1/resources/inline-edit.gif" alt="Edição inline com IA" width="80%">

**Valor típico:** reduzir fricção de edição local. **Risco típico:** mudanças aparentemente pequenas que alteram comportamento sem teste.

### Agentic Mode

A IA pode ler múltiplos arquivos, executar comandos, criar arquivos, rodar testes, interpretar erros e revisar o próprio plano. Em modo assíncrono, recebe uma tarefa e devolve um pull request.

![Modo agêntico](https://raw.githubusercontent.com/lgsreal/ai-driven-dev/main/Aula_1/resources/agentic-mode.gif)

**Valor típico:** delegar unidades inteiras de trabalho. **Risco típico:** escopo descontrolado, comandos perigosos, PRs grandes e código que ninguém entendeu de fato.

### O eixo autonomia x controle

| Nível | Modo de trabalho | Quem decide | Risco dominante | Controle típico |
|---:|---|---|---|---|
| 0 | Sugestão pontual/autocomplete | Humano aceita token a token | Erro local e distração | Revisão normal e testes existentes |
| 1 | Edição assistida em arquivo | Humano aprova diff local | Mudança sutil de comportamento | Diff pequeno, teste executado antes do commit |
| 2 | Agente local supervisionado | Humano aprova plano, comandos e diff | Escopo se expandir; comandos indevidos | Permissões, checkpoints, testes, revisão do diff |
| 3 | Agente assíncrono que abre PR | Time aprova o PR; agente executa | Trabalho plausível, mas não compreendido | Definition of Ready, limites de escopo, CI, revisão humana |
| 4 | Automação no pipeline | Política define quando executar/bloquear | Falha sistêmica e falsa sensação de governança | Regras obrigatórias, auditoria, rollback, segregação de funções |

O nível adequado depende da criticidade do sistema e da maturidade do time. Um protótipo descartável pode operar no nível 3 com controles leves; um sistema financeiro regulado não deve operar no mesmo nível sem controles rigorosos. Autonomia não é uma característica da ferramenta apenas: é uma decisão de desenho operacional.

### Sinais de que a autonomia está alta demais

* PRs grandes demais para revisão efetiva.
* Desenvolvedores incapazes de explicar o código que assinaram.
* Testes gerados junto com a implementação, mas sem validação de que realmente pegam defeitos.
* Comandos executados em ambientes compartilhados sem registro ou aprovação.
* A ferramenta vira exceção permanente a processos de segurança.

> **Para o líder:** estabeleça níveis permitidos de autonomia por criticidade de repositório. Não delegue ao mercado nem ao entusiasmo do time uma decisão que é de risco organizacional.

### Pergunta para discussão

Em qual nível de autonomia sua organização opera hoje — oficialmente e na prática?


---

# Navegação
[Índice](README.md) | [Próximo >](02-mapa-de-categorias.md)

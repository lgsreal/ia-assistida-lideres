# Navegação
[< Anterior](02-prompt-e-contexto.md) | [Índice](README.md) | [Próximo >](04-refatoracao-e-modernizacao.md)

---


## Geração de código: vibe coding versus engenharia assistida

"Vibe coding" descreve um fluxo em que a pessoa descreve vagamente o desejo, aceita blocos gerados e itera pela aparência do resultado. Pode ser útil para exploração e protótipos descartáveis. **Engenharia assistida** é diferente: há intenção explícita, restrições, verificação e responsabilidade humana.

### Fluxo recomendado: spec → plano → implementação → verificação

1. **Spec:** escreva objetivo, comportamento esperado, critérios de aceite, entradas/saídas e não objetivos.
2. **Plano:** peça decomposição pequena e ordenada antes do código. Em ferramentas com *plan mode*, use-o para revisar abordagem e arquivos afetados.
3. **Implementação:** execute uma tarefa de cada vez, com diffs pequenos. Interrompa quando a ferramenta expandir escopo.
4. **Verificação:** rode testes, analise diff, questione decisões e exija evidências. Critérios de aceite vêm antes do código, não depois.

### Exemplo de prompt de implementação

```text
Implemente a regra de desconto VIP no módulo de pedidos.

Critérios de aceite:
- Clientes VIP recebem 15% sobre itens, limitado a R$ 500 por pedido.
- Cupom não acumula com desconto VIP.
- Frete não entra na base do desconto.
- Totais devem ser arredondados para centavos apenas no final.

Restrições:
- Não altere assinaturas públicas.
- Não adicione dependências.
- Faça a menor alteração legível possível.

Entregue: plano, diff proposto, testes necessários e comandos de verificação.
```

### Onde gerar código vale a pena

* Boilerplate, DTOs, adapters, scripts de migração e integrações padronizadas.
* Protótipos, spikes e provas de conceito com descarte explícito.
* Testes parametrizados, massa de dados e casos de borda.
* Código em tecnologia conhecida pelo revisor, com feedback automatizado rápido.

### Onde exige cautela

* Regras centrais de domínio e cálculos financeiros.
* Criptografia, autenticação, autorização e tratamento de dados sensíveis.
* Concorrência, transações distribuídas, retries e consistência eventual.
* Código de infraestrutura com poder destrutivo.
* Trechos que o time não consegue revisar por falta de conhecimento.

### O que a evidência diz — e o que ela não diz

O experimento controlado de [Peng et al. (2023)](https://arxiv.org/abs/2302.06590) encontrou conclusão **55,8% mais rápida** de uma tarefa específica — implementar um servidor HTTP em JavaScript — por desenvolvedores com Copilot. É evidência importante de ganho potencial em tarefa controlada e relativamente independente.

Já o estudo da [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), em tarefas reais de repositórios open source maduros, encontrou desenvolvedores experientes **19% mais lentos** com as ferramentas disponíveis no início de 2025, apesar de expectativa e percepção de ganho. O contraste não é contradição: contexto, familiaridade, qualidade exigida, complexidade do repositório e integração mudam o resultado.

> **Para o líder:** não generalize nem a promessa de 55,8% nem o slowdown de 19%. Meça no seu fluxo e diferencie protótipo, feature, manutenção e sistema crítico.

### Pergunta para discussão

Quais tipos de tarefa na sua organização são "verificáveis o suficiente" para delegar código à IA — e quais nunca deveriam entrar nessa categoria?


---

# Navegação
[< Anterior](02-prompt-e-contexto.md) | [Índice](README.md) | [Próximo >](04-refatoracao-e-modernizacao.md)

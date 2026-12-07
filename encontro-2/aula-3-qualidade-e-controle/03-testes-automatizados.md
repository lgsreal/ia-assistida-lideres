# Navegação
[< Anterior](02-code-review-assistido.md) | [Índice](README.md) | [Próximo >](04-definition-of-done.md)

---


## Testes automatizados: a rede de segurança da velocidade

IA aumenta a velocidade de mudança. Testes automatizados aumentam a velocidade **com confiança**. Sem eles, cada ganho de escrita é pago em medo, revisão manual e incidentes. A questão gerencial não é "qual a cobertura?" e sim "quais comportamentos importantes estão protegidos contra regressão?".

### Pirâmide de testes

| Camada | Função | Característica desejada |
|---|---|---|
| Unitários | Regras e funções isoladas | Rápidos, numerosos, determinísticos |
| Integração | Banco, fila, APIs, contratos | Reproduzíveis e próximos do ambiente real |
| End-to-end | Fluxos críticos de usuário | Poucos, estáveis e focados em valor |
| Exploratórios/operacionais | Caos, segurança, performance e produção | Direcionados por risco |

A IA ajuda a gerar testes em todas as camadas, mas o líder deve desconfiar de volume sem propósito. Testes frágeis demais aumentam custo; testes mocks demais certificam a própria imaginação.

### Testes de caracterização

Em legado, testes de caracterização capturam o comportamento atual antes da mudança. Eles são diferentes de testes de especificação: não afirmam que o sistema está certo; afirmam que ele se comporta assim hoje. São pré-requisito para refatoração segura.

### AI-TDD na prática

1. Escreva critérios de aceite antes de implementar.
2. Peça à IA uma matriz de casos: feliz, borda, erro, segurança e regressão.
3. Revise a intenção dos casos e remova testes triviais.
4. Gere testes que falham.
5. Implemente o mínimo.
6. Refatore com testes verdes.
7. Verifique se a IA não "ajustou o teste para passar" sem justificativa de requisito.

### Geração de casos de borda e massa de dados

A IA é forte como "QA adversário":

> "Analise este serviço e gere cenários que um tester malicioso exploraria: entradas nulas, strings longas, Unicode, SQL Injection, valores negativos, overflow, concorrência e datas limite. Para cada cenário, indique comportamento esperado e teste automatizável."

Para contexto brasileiro, pode gerar massa com regras locais:

> "Gere 20 registros fictícios de clientes brasileiros para teste. CPFs devem ser válidos pelo algoritmo de dígito verificador, claramente fictícios, e nenhum dado deve representar pessoa real."

Nunca use dados reais de clientes como massa conveniente. LGPD e segurança exigem minimização, finalidade e controle.

### Cobertura não é qualidade

Cobertura mede linhas executadas, não defeitos detectados. Uma suíte pode ter 90% de cobertura e asserts inúteis. Para código crítico, **mutation testing** introduz pequenos defeitos artificiais e verifica se os testes falham. Se mutantes sobrevivem, os testes não estão observando comportamento suficiente.

Sinais de teste gerado por IA de baixa qualidade:

* assert apenas de que não lança exceção;
* mock configurado para retornar exatamente o que a implementação espera;
* teste copiado com nomes genéricos;
* ausência de casos de erro;
* alteração de teste antigo sem explicação de mudança de requisito.

> **Para o líder:** pergunte "quais mutantes ou defeitos reais esses testes pegariam?", não apenas "qual a cobertura?". A função econômica do teste é reduzir o custo do erro.

### Pergunta para discussão

Qual fluxo crítico do seu sistema não poderia ser refatorado hoje com segurança por falta de testes — e o que isso custa por trimestre?


---

# Navegação
[< Anterior](02-code-review-assistido.md) | [Índice](README.md) | [Próximo >](04-definition-of-done.md)

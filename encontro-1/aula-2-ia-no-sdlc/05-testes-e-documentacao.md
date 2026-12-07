# Navegação
[< Anterior](04-refatoracao-e-modernizacao.md) | [Índice](README.md) | [Próximo >](06-troubleshooting-assistido.md)

---


## Testes e documentação no fluxo com IA

Testes e documentação são dois mecanismos de feedback. O primeiro responde "o comportamento continua correto?"; o segundo responde "alguém consegue entender e operar o sistema?". A IA reduz o custo de produzir ambos, mas não reduz a necessidade de julgamento.

### AI-TDD: a inversão de fricção

No TDD tradicional, o teste exige esforço antes da implementação. No AI-TDD, o esforço humano se desloca para a definição precisa de intenção, enquanto a IA produz a verbosidade do teste e depois a implementação.

Fluxo Red-Green-Refactor 2.0:

1. **Red:** forneça requisito/contrato e peça testes para casos felizes, bordas e erros. Eles devem falhar porque a implementação ainda não existe.
2. **Green:** peça a implementação mínima para passar nos testes aprovados pelo humano.
3. **Refactor:** com a rede pronta, peça melhoria de legibilidade e aderência aos padrões, sem mudar comportamento.

Exemplo:

> "Dado este contrato de cálculo de pedido, gere testes unitários cobrindo cliente comum, VIP, cupom fixo, cupom percentual, frete grátis, cupom inexistente e arredondamento. Ainda não implemente a regra nova."

A profundidade sobre qualidade de testes ficará para a Aula 3; aqui o ponto é posicionar testes como parte do fluxo de desenvolvimento assistido.

### Documentação como código com Mermaid

A documentação falha quando vive longe do código. Mermaid permite representar diagramas como texto versionável e renderizável no GitHub e em várias ferramentas. A IA é boa em extrair uma primeira versão do fluxo e transformar em diagrama — desde que um humano valide se o desenho representa o comportamento real.

Exemplo de sequência:

```mermaid
sequenceDiagram
    actor Cliente
    participant API as API de Pedidos
    participant Servico as Servico de Calculo
    participant Repo as Repositorio

    Cliente->>API: POST /pedidos
    API->>Servico: validar e calcular total
    Servico->>Repo: consultar cliente e cupom
    Repo-->>Servico: dados do pedido
    Servico-->>API: total, desconto e frete
    API-->>Cliente: 201 Created
```

### Prompt de documentação responsável

```text
Leia o módulo pedidos.py e produza:
1. Uma explicação de 8 linhas para um novo membro do time.
2. Um diagrama Mermaid de sequência do fluxo de cálculo.
3. Uma lista de comportamentos inferidos que precisam de confirmação humana.
Não documente como fato nada que não esteja evidenciado no código.
```

O terceiro item é central: documentação gerada por IA tende a transformar inferência em afirmação. Exigir incertezas explícitas reduz esse risco.

> **Para o líder:** testes são a licença para acelerar; documentação é a memória institucional. Exija que ambos evoluam junto com o código, mas revise se representam comportamento real.

### Pergunta para discussão

Na sua organização, documentação é tratada como artefato vivo do sistema ou como obrigação burocrática que nasce obsoleta?


---

# Navegação
[< Anterior](04-refatoracao-e-modernizacao.md) | [Índice](README.md) | [Próximo >](06-troubleshooting-assistido.md)

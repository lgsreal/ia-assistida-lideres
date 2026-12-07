# Navegação
[Índice](README.md) | [Próximo >](02-pilotos.md)

---


## Métricas: medir o sistema, não a empolgação

A adoção de IA é cheia de relatos de produtividade. Alguns são reais; muitos são percepção. O estudo da [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) é um alerta metodológico: participantes esperavam reduzir tempo em 24%, acreditaram ter reduzido 20%, mas levaram 19% mais tempo naquele contexto. A lição executiva é direta: **meça, não pergunte só**.

### Frameworks de referência

* **DORA:** mede desempenho de entrega por frequência de deploy, lead time de mudanças, taxa de falha de mudança e tempo de recuperação de deploy com falha; o [modelo atual](https://dora.dev/guides/dora-metrics-four-keys/) inclui também a **taxa de retrabalho de deploy** (*deployment rework rate*: deploys não planejados que acontecem em consequência de incidentes em produção), especialmente relevante quando a IA acelera a produção de código. São métricas de resultado do sistema de entrega, não produtividade individual.
* **SPACE:** produtividade é multidimensional — satisfação e bem-estar, performance, atividade, comunicação/colaboração, eficiência/fluxo. Nenhuma métrica única representa produtividade.
* **DevEx:** experiência do desenvolvedor pode ser analisada por feedback loops, carga cognitiva e flow state. IA pode melhorar feedback e fluxo, mas também aumentar carga de revisão e alternância de contexto.

Esses frameworks evitam reducionismo. A pergunta não é "quantas linhas a IA escreveu?", mas "o sistema sociotécnico entrega melhor, com qualidade e sustentabilidade?".

### Métricas específicas de IA em quatro camadas

| Camada | Métricas possíveis | Pergunta respondida |
|---|---|---|
| Adoção | usuários ativos, frequência, superfícies usadas, tarefas delegadas | Quem usa, onde e com que regularidade? |
| Fluxo/entrega | lead time, cycle time de PR, tempo de revisão, tamanho de PR, throughput | O trabalho flui mais rápido até produção? |
| Qualidade/risco | change failure rate, defeitos escapados, vulnerabilidades, retrabalho, incidentes, rollback | Estamos entregando com mais ou menos confiança? |
| Experiência | satisfação, carga cognitiva percebida, interrupções, confiança no código gerado | O trabalho ficou melhor ou apenas mais intenso? |

### Antipadrões de métrica

* **Linhas de código geradas:** mede produção de texto, não valor. Pode incentivar inchaço.
* **Percentual de código escrito por IA como meta:** vira objetivo de uso, não de resultado.
* **Taxa de aceitação de sugestões:** alta aceitação pode indicar utilidade — ou baixa criticidade do usuário.
* **Velocidade individual isolada:** ignora revisão, integração e operação.
* **Economia estimada por autocomplete:** converte segundos imaginários em benefício financeiro sem observar fluxo.

Aqui vale a **Lei de Goodhart**: quando uma medida vira meta, ela deixa de ser boa medida. Se a meta for "80% do código com IA", o time otimizará o percentual, não o resultado.

### Desenho mínimo de leitura

Nunca interprete uma métrica sem contrapeso. Exemplos de pares:

* throughput + change failure rate;
* tempo de implementação + tempo de revisão;
* frequência de uso + satisfação/carga cognitiva;
* velocidade de entrega + retrabalho;
* volume de testes + defeitos escapados ou mutantes mortos.

### Instrumentação prática

1. Defina baseline por tipo de trabalho antes do piloto.
2. Compare janelas e/ou grupos semelhantes; anote mudanças de escopo, time e demanda.
3. Combine dados de sistema (Git, CI, incidentes) com pesquisas curtas de experiência.
4. Revise distribuições, não apenas médias: um ganho em tarefas pequenas pode coexistir com perda em tarefas complexas.
5. Transforme achados em hipóteses operacionais, não em julgamento individual.

Use o [scorecard de métricas](../../templates/scorecard-metricas.md) para operacionalizar.

> **Para o líder:** métrica de IA deve responder decisão: escalar, ajustar, restringir ou parar. Se ela não muda decisão nenhuma, é telemetria decorativa.

### Pergunta para discussão

Qual par de métricas mostraria, em 90 dias, se a IA está melhorando entrega real no seu contexto sem degradar estabilidade?


---

# Navegação
[Índice](README.md) | [Próximo >](02-pilotos.md)

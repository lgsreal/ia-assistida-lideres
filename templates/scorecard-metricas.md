# Scorecard de métricas para IA assistida

**Instruções:** escolha poucas métricas acionáveis. Toda métrica de ganho deve ter contrapeso. Registre fonte, baseline, meta, frequência e dono.

## Scorecard

| Métrica | Camada | Fonte de dado | Baseline | Meta | Frequência | Dono | Contrapeso |
|---|---|---|---|---|---|---|---|
| Ex.: cycle time mediano de PR | Fluxo/entrega | Git/CI | 4,2 dias | -15% em 8 semanas | Semanal | Engenharia | change failure rate |
| Ex.: tempo até primeira revisão | Fluxo/entrega | GitHub | 1,5 dia | -20% | Semanal | Tech lead | qualidade dos comentários/retrabalho |
| Ex.: change failure rate | Qualidade/risco | Incidentes/deploys | 18% | não aumentar | Quinzenal | Operações | throughput |
| Ex.: satisfação/carga cognitiva | Experiência | pesquisa curta | 3,4/5 | não reduzir | Quinzenal | People/Engenharia | entrega sustentável |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

## Camadas possíveis

* **Adoção:** usuários ativos, frequência de uso, superfícies, tarefas delegadas.
* **Fluxo/entrega:** lead time, cycle time de PR, tempo de revisão, throughput, tamanho de PR.
* **Qualidade/risco:** change failure rate, defeitos escapados, vulnerabilidades, retrabalho, incidentes, rollback.
* **Experiência:** satisfação, carga cognitiva, flow, interrupções, confiança.

## Antipadrões

* linhas de código geradas;
* percentual de código escrito por IA como meta;
* taxa de aceitação de sugestões como proxy de valor;
* contagem de prompts;
* economia estimada sem observar fluxo;
* métrica sem baseline ou dono.

## Revisão

| Data | Observação | Decisão tomada |
|---|---|---|
|  |  |  |
|  |  |  |

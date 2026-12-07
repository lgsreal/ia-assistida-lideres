# Navegação
[< Anterior](01-metricas.md) | [Índice](README.md) | [Próximo >](03-padronizacao.md)

---


## Pilotos: transformar entusiasmo em evidência

Um piloto de IA não é um teste de ferramenta. É um experimento organizacional sobre fluxo de trabalho, controles, pessoas e resultados. O objetivo é aprender com risco limitado e produzir uma decisão explícita: escalar, adaptar, restringir ou encerrar.

### Estrutura de um bom piloto

| Elemento | Recomendação | Erro comum |
|---|---|---|
| Hipótese | Afirmação falsificável sobre fluxo/resultado | "Vamos avaliar se a ferramenta é boa" |
| Escopo | 1 a 3 times, tipos de tarefa delimitados | Abrir para todos sem segmentação |
| Duração | 6 a 12 semanas, conforme ciclo de entrega | Piloto eterno ou curto demais para atravessar revisão/deploy |
| Baseline | Métricas de 4 a 8 semanas anteriores, se possível | Começar sem saber estado inicial |
| Comparação | Grupo similar, histórico ou alternância por tipo de tarefa | Comparar com percepção ou com trimestre incomparável |
| Critérios de sucesso | Resultados e contrapesos definidos antes | Mudar a meta durante o jogo |
| Critérios de saída | Condições de stop/rollback | Continuar por investimento afetivo |
| Enablement | Treinamento, playbooks, champions e suporte | Distribuir licença e esperar adoção |
| Riscos | Dados, IP, segurança, operação, custo | Tratar risco como rodapé |
| Custo | Licença, uso, tempo de treinamento, plataforma e operação | Medir só licença |
| Checkpoints | Revisão quinzenal ou mensal com decisões | Coletar dados sem governar o experimento |

### Exemplo preenchido — fictício

**Contexto:** fintech com 40 desenvolvedores, sistema legado Java, revisão saturada e forte exigência de segurança.

* **Hipótese:** em manutenção corretiva e testes de integração, um agente de IDE + instruções de projeto reduzirá cycle time de PR em 15% sem aumento de change failure rate nem vulnerabilidades bloqueantes.
* **Escopo:** 2 times de backend, 14 pessoas, 8 semanas; excluídos pagamentos críticos, criptografia e dados reais de clientes.
* **Baseline:** cycle time mediano de PR 4,2 dias; tempo de primeira revisão 1,5 dia; change failure rate 18%; cobertura e defeitos registrados.
* **Comparação:** histórico dos mesmos times + um time similar sem acesso ampliado.
* **Sucesso:** redução de 15% no cycle time, redução de 20% no tempo de primeira revisão, sem deterioração relevante de falhas/retrabalho; satisfação neutra ou positiva.
* **Saída:** duas vulnerabilidades bloqueantes atribuíveis ao fluxo, aumento relevante de incidentes, impossibilidade de auditoria ou custo acima do teto aprovado.
* **Enablement:** 2h de treinamento, guia de prompts internos, AGENTS.md, office hours semanal, champions por time.
* **Controles:** PR máximo orientativo, DoD com IA, pipeline SAST/SCA, dados fictícios, revisão humana obrigatória.
* **Decisão final:** escalar, adaptar escopo, restringir casos de uso ou encerrar.

### Armadilhas de desenho

* Selecionar só entusiastas e generalizar para a organização.
* Misturar mudança de ferramenta com mudança de processo sem registrar ambas.
* Medir tempo de codificação, mas ignorar revisão e incidentes.
* Não definir dados permitidos nem repositórios excluídos.
* Escolher caso crítico demais para primeiro experimento ou trivial demais para gerar evidência.

Use o [canvas de piloto](../../templates/canvas-piloto.md) e o [scorecard de métricas](../../templates/scorecard-metricas.md).

> **Para o líder:** piloto bom produz decisão mesmo quando o resultado é negativo. Se nenhum resultado possível faria você mudar de curso, não é experimento — é ritual de confirmação.

### Pergunta para discussão

Qual hipótese de IA na sua organização é importante o suficiente para merecer um piloto sério nas próximas 12 semanas?


---

# Navegação
[< Anterior](01-metricas.md) | [Índice](README.md) | [Próximo >](03-padronizacao.md)

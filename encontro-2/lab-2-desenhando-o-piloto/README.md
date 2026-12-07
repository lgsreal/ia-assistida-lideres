# [Engenharia de Software com IA Assistida para Líderes](../../README.md)
## Lab 2 - Desenhando o piloto de IA da sua organização

*Prof. MSc. Luiz Real*

---
**Encontro:** 2 | **Duração sugerida:** 60 min | **Formato:** grupos de 3 a 5 pessoas, idealmente os mesmos do Lab 1

## Objetivo

Desenhar um piloto de adoção de IA assistida que uma liderança executiva poderia aprovar: ferramenta, escopo, hipótese, baseline, métricas, controles, accountability e critérios de saída.

## Casos

Cada grupo pode escolher:

1. a empresa real de um integrante, sem expor dados confidenciais; ou
2. o caso fictício abaixo.

### Caso fictício: FinancaX

A FinancaX é uma fintech regulada com 40 desenvolvedores. O principal sistema é um monolito Java de 12 anos, com testes inconsistentes e revisão concentrada em poucos seniores. Há pressão para acelerar entregas regulatórias, mas incidentes recentes deixaram o comitê cético em relação a IA. O time usa GitHub e pipeline com testes, SAST e análise de dependências, mas os gates nem sempre são respeitados sob pressão.

## Roteiro cronometrado

### 1. Escolha de ferramenta(s) — 10 min

Use a [matriz de avaliação de ferramentas](../../templates/matriz-avaliacao-ferramentas.md). Escolha uma ou duas ferramentas/categorias para o piloto. Registre pesos, notas e incógnitas. A decisão corporativa deve considerar a **oferta enterprise**, não o free tier individual: compare, por exemplo, Copilot Business/Enterprise, Claude/Codex em oferta enterprise e Antigravity via Gemini Enterprise/Google Cloud. Não perca tempo procurando preço exato; avalie o mecanismo de custo e os controles administrativos.

### 2. Canvas do piloto — 15 min

Preencha o [canvas de piloto](../../templates/canvas-piloto.md):

* hipótese falsificável;
* escopo de 1 a 3 times e 6 a 12 semanas;
* baseline;
* comparação;
* critérios de sucesso e de saída;
* riscos, custo e enablement;
* checkpoints.

### 3. Scorecard de métricas — 10 min

Use o [scorecard de métricas](../../templates/scorecard-metricas.md). Escolha 4 a 6 métricas com fonte de dado, baseline, meta, frequência e dono. Inclua pelo menos uma métrica de fluxo e uma contrapeso de qualidade/risco.

### 4. DoD, RACI e política — 10 min

A partir da [Definition of Done com IA](../../templates/definition-of-done-ia.md), escolha os itens obrigatórios para o piloto. Defina um RACI resumido e escreva **três regras não negociáveis** que entrariam na política de uso. Considere dados pessoais, autonomia por criticidade e aprovação humana.

### 5. Pitch executivo — 15 min

Cada grupo apresenta um pitch de **3 minutos** para o comitê executivo simulado (turma e professor), seguido de perguntas.

Estrutura sugerida:

1. problema e hipótese;
2. escopo e ferramentas;
3. métricas e baseline;
4. controles e governança;
5. decisão solicitada.

## Trilha técnica opcional

Configure o AI Code Reviewer demonstrado em [05-demo-ai-code-reviewer](../aula-3-qualidade-e-controle/05-demo-ai-code-reviewer.md) em um fork descartável e anexe ao piloto: workflow, exemplo de comentário, análise de precisão/ruído e decisão sobre bloqueio ou alerta. Se desejar, use Antigravity ou Jules para gerar um PR de exemplo que o AI Code Reviewer revisará; mantenha o exercício em repositório próprio e não sensível.

## Entregável

Um markdown ou PDF com:

* matriz de avaliação preenchida;
* canvas do piloto;
* scorecard de métricas;
* DoD adaptada;
* RACI e três regras de política;
* riscos e critérios de saída;
* opcionalmente, evidências da trilha técnica.

## Critérios de avaliação

* A hipótese é falsificável e relevante.
* Métricas têm contrapeso e baseline.
* Os controles são proporcionais à criticidade.
* Accountability humana está clara.
* O piloto produz decisão ao final, independentemente do resultado.

---
[< Encontro 2](../README.md) | [Início](../../README.md)

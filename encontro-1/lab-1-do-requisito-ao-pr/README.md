# [Engenharia de Software com IA Assistida para Líderes](../../README.md)
## Lab 1 - Do requisito ao PR com IA

*Prof. MSc. Luiz Real*

---
**Encontro:** 1 | **Duração sugerida:** 60 min | **Formato:** grupos de 3 a 5 pessoas

## Objetivo

Percorrer um ciclo completo de engenharia assistida: transformar demanda de negócio em critérios de aceite, entender código legado, investigar um bug, implementar uma regra nova, documentar e preparar a mudança como se fosse um pull request.

O objetivo não é "usar IA o máximo possível". É observar onde ela acelera, onde erra com confiança e quais controles humanos são indispensáveis.

## Trilhas

### Trilha A — sem código local

Use apenas um chat de IA (ChatGPT, Claude ou Gemini). Copie e cole trechos dos arquivos do [projeto](projeto/README.md) no chat. Você pode simular execução pedindo que a IA analise o comportamento, mas registre a limitação de não executar testes de verdade.

### Trilha B — técnica

Use Copilot, Codex, Claude Code ou IDE AI-first rodando o projeto localmente:

```bash
cd encontro-1/lab-1-do-requisito-ao-pr/projeto
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

Não existem testes iniciais: criá-los faz parte do laboratório. Execute também `python3 pedidos.py` para observar a falha.

## Demanda de negócio

> O comercial quer lançar um benefício para clientes VIP: eles devem receber **15% de desconto sobre os itens**, limitado a **R$ 500 por pedido**. Cupons promocionais **não acumulam** com o benefício VIP. O frete não participa da base de cálculo do desconto. O sistema atual calcula pedidos, mas contém regras confusas e um erro em produção.

## Roteiro cronometrado

### 1. Requisito — 10 min

**Objetivo:** converter a demanda em user story e critérios de aceite Given/When/Then.

Prompt sugerido:

```text
Atue como um product owner experiente. Transforme a demanda abaixo em uma user story e critérios de aceite no formato Given/When/Then. Inclua casos de limite e ambiguidades que precisam de decisão de negócio.

[demanda de negócio]
```

Observe: a IA inventou regras não ditas? Separou fato, inferência e pergunta?

### 2. Testes de caracterização — 10 min

**Objetivo:** entender o comportamento atual de `pedidos.py` antes de alterá-lo.

Prompt sugerido:

```text
Analise pedidos.py como código legado. Primeiro explique o comportamento atual com evidências no código. Depois proponha testes de caracterização para o fluxo principal e para casos de borda. Não corrija nada ainda; queremos capturar o comportamento atual como baseline.
```

Trilha B: implemente alguns testes e execute `pytest`. Trilha A: revise manualmente se os testes propostos descrevem comportamento real ou desejo.

### 3. Troubleshooting — 10 min

**Objetivo:** investigar o bug existente usando `projeto/logs/erro-producao.log`.

Prompt sugerido:

```text
Investigue o incidente sem assumir minha hipótese. Use o log sanitizado e o código abaixo. Proponha até 5 hipóteses ranqueadas, evidências pró/contra e o experimento que melhor discrimina as duas primeiras. Depois proponha reprodução mínima, correção e teste de regressão.

[log]
[código]
```

Antes de colar o log, observe que há dados fictícios de cliente. Pratique sanitização: mascare e-mail e CPF. Na Trilha B, execute `python3 pedidos.py` e compare com o log.

### 4. Refatoração + implementação — 15 min

**Objetivo:** implementar a regra VIP mantendo os testes verdes e reduzindo a confusão do código.

Prompt sugerido:

```text
Implemente a regra VIP descrita nos critérios de aceite. Restrições: não adicionar dependências; não alterar assinaturas públicas sem justificar; fazer a menor alteração legível possível; cupons não acumulam com VIP; frete não entra na base de desconto. Antes de codificar, apresente plano. Depois de codificar, informe verificação executada.
```

Observe: a ferramenta mudou mais do que o necessário? Preservou comportamento? Explicou arredondamento e acumulação?

### 5. Documentação — 5 min

**Objetivo:** produzir documentação mínima útil.

Prompt sugerido:

```text
Com base no código final, produza uma docstring objetiva para a função principal, um parágrafo de README e um diagrama Mermaid de sequência do fluxo de cálculo. Liste separadamente qualquer comportamento inferido que precise de confirmação humana.
```

### 6. Debrief — 10 min

Cada grupo responde por escrito:

1. Onde a IA acelerou de fato?
2. Onde ela errou com confiança?
3. O que exigiu julgamento humano?
4. Que controle você exigiria do seu time antes do merge?
5. O que mudaria no prompt/processo se repetisse o exercício?

## Entregável

Um arquivo markdown contendo:

* user story e critérios de aceite;
* registro de testes de caracterização;
* diagnóstico do bug e evidências;
* resumo da implementação;
* diagrama/documentação gerada;
* respostas do debrief;
* registro de prompts conforme o template abaixo.

### Template de registro de prompts

| Etapa | Ferramenta | Prompt/resumo | Resultado útil | Erro/limitação | Avaliação humana |
|---|---|---|---|---|---|
| Requisito |  |  |  |  |  |
| Testes |  |  |  |  |  |
| Troubleshooting |  |  |  |  |  |
| Implementação |  |  |  |  |  |
| Documentação |  |  |  |  |  |

## Critérios de avaliação

* Evidência importa mais que fluência da resposta.
* O bug deve ser reproduzido ou logicamente demonstrado antes da correção.
* O comportamento antigo e a nova regra devem estar separados.
* A documentação não deve transformar inferência em fato.
* O registro deve mostrar julgamento humano, não apenas prompts copiados.

---
[< Encontro 1](../README.md) | [Início](../../README.md)

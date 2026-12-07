# [Engenharia de Software com IA Assistida para Líderes](../../README.md)
## Lab 1 - Do requisito ao PR com IA

*Prof. MSc. Luiz Real*

---
**Encontro:** 1 | **Duração sugerida:** 60 min | **Formato:** grupos de 3 a 5 pessoas

## Objetivo

Percorrer um ciclo completo de engenharia assistida: transformar demanda de negócio em critérios de aceite, entender código legado, investigar um bug, implementar uma regra nova, documentar e preparar a mudança como se fosse um pull request.

O objetivo não é "usar IA o máximo possível". É observar onde ela acelera, onde erra com confiança e quais controles humanos são indispensáveis — inclusive a diferença entre trabalhar em par com um agente e delegar trabalho assíncrono.

## Preparação antes da aula

### Contas

Recomenda-se que cada grupo tenha pelo menos uma **conta Google pessoal** (`@gmail.com`, maior de 18 anos). Ela dá acesso gratuito ao Gemini, ao Antigravity e ao Jules. Contas Google Workspace corporativas (`voce@empresa.com`) podem ter apenas cota inicial limitada e não são recomendadas para este exercício. Não use código ou dados reais da empresa em contas pessoais.

### Antigravity

A opção gratuita recomendada para a Trilha B é o Antigravity. Antes da aula:

1. Baixe e instale o aplicativo pelo quickstart oficial: <https://antigravity.google/docs/getting-started/>. No macOS, abra o `.dmg` e arraste o app para Applications; no Windows, execute o instalador `.exe`; no Linux, use o pacote indicado para sua distribuição.
2. Faça login com a conta Google pessoal.
3. Se preferir terminal, instale o CLI seguindo a documentação oficial. No momento da preparação deste material, o comando documentado era:

   ```bash
   curl -fsSL https://antigravity.google/cli/install.sh | bash
   agy --version
   ```

4. Abra **Settings** e, se preferir, desative a coleta de dados/telemetria.

As telas e comandos podem mudar; em caso de divergência, siga a documentação oficial.

## Trilhas

### Trilha A — sem código local

Use apenas um chat de IA. A recomendação gratuita é o **Gemini** com conta Google pessoal; ChatGPT e Claude são alternativas. Copie e cole trechos dos arquivos do [projeto](projeto/README.md) no chat. Você pode simular execução pedindo que a IA analise o comportamento, mas registre a limitação de não executar testes de verdade.

### Trilha B — técnica, com pair agent

Use **Antigravity** (aplicativo/IDE ou `agy` no terminal) rodando o projeto localmente. Copilot, Codex e Claude Code são alternativas para quem já tem acesso corporativo ou assinatura.

```bash
cd encontro-1/lab-1-do-requisito-ao-pr/projeto
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

Não existem testes iniciais: criá-los faz parte do laboratório. Execute também `python3 pedidos.py` para observar a falha.

Dicas específicas do Antigravity:

* use `/plan` quando a mudança tiver várias etapas;
* revise o implementation plan antes de autorizar o agente a editar;
* observe o walkthrough, os artefatos e o diff produzidos — eles são evidência de revisão, não substituto da revisão;
* o arquivo [`projeto/AGENTS.md`](projeto/AGENTS.md) é lido pelo Antigravity e mostra como contexto versionado orienta o agente.

### Trilha C — opcional: delegação assíncrona com Jules

Para grupos rápidos, ou como contraste na etapa 4, use o [Jules](https://jules.google/): suba a pasta `projeto/` para um repositório GitHub próprio e delegue a implementação da regra VIP com critérios de aceite claros. O plano gratuito tem limite de 15 tarefas por janela móvel de 24 horas e 3 tarefas concorrentes; não dependa dele para todos os grupos terminarem ao mesmo tempo.

Compare o PR produzido pelo Jules com o resultado da Trilha B: escopo, testes, clareza do diff, qualidade da explicação e tempo de revisão. Não use o repositório da disciplina nem código corporativo.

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

No Antigravity, use `/plan`, revise o implementation plan e só então autorize a execução. Na Trilha C, delegue ao Jules nesta etapa e compare o resultado quando ele terminar. Em todas as trilhas, observe: a ferramenta mudou mais do que o necessário? Preservou comportamento? Explicou arredondamento e acumulação?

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
6. O que mudou quando o modo foi pair programming com agente versus delegação assíncrona? Quando você escolheria cada modo?

## Entregável

Um arquivo markdown contendo:

* user story e critérios de aceite;
* registro de testes de caracterização;
* diagnóstico do bug e evidências;
* resumo da implementação;
* diagrama/documentação gerada;
* comparação entre trilhas, se mais de uma foi usada;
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
* Dados fictícios do log devem ser sanitizados antes de envio a qualquer ferramenta.

---
[< Encontro 1](../README.md) | [Início](../../README.md)

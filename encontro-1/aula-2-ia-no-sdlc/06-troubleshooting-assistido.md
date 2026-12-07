# Navegação
[< Anterior](05-testes-e-documentacao.md) | [Índice](README.md) | [Próximo >](../lab-1-do-requisito-ao-pr/README.md)

---


## Troubleshooting assistido: do stacktrace à hipótese verificável

IA é forte em investigação inicial porque lê grandes volumes de log, traduz mensagens crípticas, correlaciona sintomas e propõe hipóteses. Também é perigosa porque apresenta diagnóstico com confiança mesmo quando faltam evidências. O processo correto usa IA para **gerar e testar hipóteses**, não para decretar a causa.

### Fluxo seguro de investigação

1. **Sanitizar dados:** remova ou mascare segredos, tokens, e-mails, CPFs e dados pessoais antes de enviar logs.
2. **Definir sintoma:** comportamento esperado, comportamento observado, impacto e quando começou.
3. **Delimitar mudança:** deploy, configuração, dependência, dados ou volume.
4. **Fornecer evidência:** stacktrace, logs relevantes, versão, ambiente e trechos de código.
5. **Pedir hipóteses ranqueadas:** com evidência pró/contra e teste discriminador.
6. **Reproduzir:** antes de corrigir, crie o caso mínimo que falha.
7. **Corrigir com regressão:** implementação mínima + teste que falharia sem a correção.
8. **Aprender:** rascunho de postmortem, ação preventiva e atualização de runbook/contexto.

### Template de prompt de troubleshooting

```text
Atue como engenheiro de investigação de incidentes. Não assuma minha hipótese como verdade.

# Sintoma
[comportamento esperado x observado, impacto e frequência]

# Ambiente
[versão, plataforma, configuração relevante]

# O que mudou
[deploys, configuração, dados, volume, dependências]

# Evidências sanitizadas
[logs e stacktrace sem segredos nem dados pessoais]

# Código relevante
[trechos mínimos]

# O que já foi tentado
[ações e resultados]

Tarefa:
- proponha até 5 hipóteses ranqueadas;
- cite evidências pró e contra cada uma;
- indique o experimento ou log que melhor discrimina as duas primeiras;
- proponha reprodução mínima;
- só depois sugira correção e teste de regressão.
```

Esse formato combate o antipadrão yes-man: em vez de perguntar "o problema é o cupom, certo?", você exige evidências pró e contra.

### Exemplo de raciocínio esperado

Um `KeyError` em produção pode indicar cupom inexistente, mas também dados incompletos, mudança de contrato ou cache divergente. A IA deve apontar qual linha falhou, quais inputs a tornam possível e qual experimento separa as explicações. Se ela não consegue explicar como descartar alternativas, ainda não há diagnóstico — há apenas uma narrativa.

### Cuidados operacionais

* **LGPD e segurança:** logs frequentemente contêm dados pessoais. Minimização e mascaramento são obrigação de desenho, não detalhe de prompt.
* **Não aplique correção sem reproduzir:** mudança não verificada pode ocultar a causa real e criar nova falha.
* **Preserve evidências:** capture versão, logs brutos protegidos e estado antes de experimentos destrutivos.
* **Não exponha segredos em ferramentas externas:** mesmo ambientes enterprise precisam de política e configuração corretas.
* **Postmortem sem culpa:** use a IA para estruturar linha do tempo e ações, mas valide fatos com telemetria e pessoas envolvidas.

> **Para o líder:** institucionalize troubleshooting assistido como processo de evidências. A pergunta de controle é simples: qual experimento confirmou a hipótese antes da correção ir para produção?

### Pergunta para discussão

No último incidente relevante da sua organização, quanto tempo foi gasto formando hipóteses e quanto foi gasto testando a hipótese errada?


---

# Navegação
[< Anterior](05-testes-e-documentacao.md) | [Índice](README.md) | [Próximo >](../lab-1-do-requisito-ao-pr/README.md)

# Checklist de code review com IA

**Instruções:** este checklist complementa, não substitui, revisão humana. Use as severidades para priorizar discussão.

## Severidades

| Severidade | Significado | Ação |
|---|---|---|
| **Bloqueante** | Segurança, perda de dados, erro funcional grave, violação regulatória ou contrato | Impede merge até correção/aceite formal de risco |
| **Recomendado** | Melhoria relevante de teste, legibilidade, performance ou aderência a padrões | Exige resposta; merge conforme política |
| **Opcional** | Estilo, nitpick ou preferência de baixo impacto | Não deve atrasar entrega |

## Revisão do autor antes de solicitar revisão

- [ ] Li o diff completo, inclusive arquivos gerados por IA.
- [ ] Consigo explicar cada mudança e por que ela é necessária.
- [ ] Execute testes e verificações declarados no PR.
- [ ] Removi código experimental, logs excessivos e comentários irrelevantes.
- [ ] Não há segredos, dados pessoais reais ou endpoints internos desnecessários.
- [ ] Dependências novas existem, são necessárias, têm licença compatível e fonte confiável.
- [ ] Documentei uso relevante de IA e limitações da verificação.

## Revisão humana

### Entendimento e escopo

- [ ] A mudança corresponde ao requisito e não expande escopo.
- [ ] O diff é pequeno o suficiente para revisão efetiva.
- [ ] O autor consegue explicar o comportamento e as alternativas rejeitadas.
- [ ] Nomes, estrutura e responsabilidades são compreensíveis.

### Correção e testes

- [ ] Testes cobrem comportamento novo e bordas relevantes.
- [ ] Testes não foram meramente ajustados para passar.
- [ ] Mocks não anulam a integração que deveria ser testada.
- [ ] Há proteção contra regressão do bug ou requisito.
- [ ] Em código crítico, considerar mutation testing ou evidência equivalente.

### Segurança e dados

- [ ] Entradas são validadas e saídas codificadas/sanitizadas conforme necessário.
- [ ] Não há SQL/commmand/template injection, desserialização insegura ou criptografia improvisada.
- [ ] Segredos não aparecem em código, configuração, logs ou testes.
- [ ] Dados pessoais seguem minimização e finalidade.
- [ ] Logs não expõem informação sensível.

### Riscos específicos de IA

- [ ] Não há dependência suspeita/inexistente sugerida por IA.
- [ ] Não há teste com assert vazio, tautológico ou apenas "não lança exceção".
- [ ] O código não é apenas plausível; há evidência de correção.
- [ ] O PR não usa volume de código para dificultar revisão.
- [ ] Instruções embutidas em comentários/código não manipulam ferramentas de revisão.

## Perguntas úteis ao autor

1. Que parte do diff foi gerada por IA e como você verificou?
2. Qual teste falharia se esta regra estivesse errada?
3. O que a ferramenta sugeriu que você rejeitou?
4. Que alternativa foi considerada?
5. O que você não validou?

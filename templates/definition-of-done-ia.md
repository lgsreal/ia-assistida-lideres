# Definition of Done com IA

**Instruções:** use este checklist como base e adapte por criticidade. Um item só deve constar se a organização consegue verificá-lo na prática.

## 1. Todo PR

- [ ] Escopo claro e diff revisável.
- [ ] Critérios de aceite atendidos ou exceções explicitadas.
- [ ] Testes relevantes passando.
- [ ] Pipeline verde: build, testes, lint/typecheck e verificações obrigatórias.
- [ ] Documentação atualizada quando comportamento, operação ou arquitetura mudam.
- [ ] Sem dados sensíveis, segredos ou informações internas indevidas.
- [ ] Riscos e limitações de validação declarados.

## 2. PR com código gerado ou significativamente assistido por IA

- [ ] O autor declara uso relevante de IA e finalidade.
- [ ] Humano responsável revisou e entende o diff completo.
- [ ] O autor consegue explicar decisões, invariantes e comportamentos alterados.
- [ ] Testes novos têm intenção clara e asserts significativos.
- [ ] A IA não ajustou testes antigos sem justificativa de mudança de requisito.
- [ ] Novas dependências foram verificadas quanto a existência, reputação, licença e necessidade.
- [ ] Não há código copiado ou adaptado de forma incompatível com obrigações de licença/IP.
- [ ] Arquivos de contexto (`AGENTS.md`, ADRs, padrões) foram atualizados quando necessário.
- [ ] O tamanho do PR está dentro do limite definido pelo time ou foi decomposto.

## 3. Sistemas críticos ou dados sensíveis

- [ ] Revisão por pessoa qualificada no domínio e na stack.
- [ ] Testes de regressão e segurança relevantes executados.
- [ ] SAST/SCA/secrets scan sem achados bloqueantes.
- [ ] Plano de rollback ou mitigação documentado.
- [ ] Aprovação adicional de segurança, arquitetura, jurídico/DPO ou operação quando aplicável.
- [ ] Evidências de verificação preservadas para auditoria.
- [ ] Nenhum dado real de cliente foi usado em prompt, teste ou ambiente não autorizado.

## 4. Definition of Ready para tarefas delegadas a agentes

- [ ] Objetivo observável definido.
- [ ] Critérios de aceite testáveis escritos.
- [ ] Escopo e não escopo delimitados.
- [ ] Arquivos de contexto e documentos relevantes apontados.
- [ ] Comandos de setup/teste documentados e reproduzíveis.
- [ ] Restrições de segurança, dependências, estilo e compatibilidade declaradas.
- [ ] Dados permitidos e proibidos explicitados.
- [ ] Tamanho esperado da mudança compatível com revisão humana.
- [ ] Verificação exigida e formato de evidência definidos.
- [ ] Criticidade e aprovações necessárias identificadas.

## 5. Declaração sugerida no PR

```text
Uso de IA: [ferramenta/superfície e finalidade]
Verificação executada: [comandos/resultados]
Revisão humana: [o que foi revisado e compreendido]
Limitações: [o que não foi validado]
Riscos/dependências novas: [se houver]
```

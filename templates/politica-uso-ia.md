# Política de uso de IA em desenvolvimento de software

**Instruções:** este é um modelo de 1 a 2 páginas. Deve ser adaptado por jurídico/DPO, segurança e liderança de engenharia. Política boa é curta, operacional e revisada periodicamente.

## 1. Objetivo e escopo

Esta política define o uso aceitável de ferramentas de inteligência artificial no desenvolvimento, revisão, teste, documentação, operação e manutenção de software da organização. Aplica-se a colaboradores, prestadores e agentes automatizados que acessem código, documentação, incidentes ou dados corporativos.

## 2. Princípios

* Humanos permanecem responsáveis pelas decisões e pelo código integrado.
* Dados e credenciais são protegidos por minimização e necessidade.
* Autonomia é proporcional à criticidade e à capacidade de verificação.
* Uso de IA deve ser rastreável quando material para o trabalho entregue.
* Ferramentas aprovadas devem ser o caminho mais fácil de fazer a coisa certa.

## 3. Ferramentas aprovadas

| Ferramenta/serviço | Categorias permitidas | Dados permitidos | Restrições | Responsável |
|---|---|---|---|---|
| `[preencher]` |  |  |  |  |
| `[preencher]` |  |  |  |  |

Ferramentas não listadas não devem receber código, documentação interna, logs, credenciais ou dados corporativos sem aprovação formal.

Contas pessoais e free tiers individuais podem ser usados apenas para treinamento, estudo e código não sensível sem vínculo com a organização. É proibido usá-los para código, documentação, logs, credenciais, incidentes ou dados da organização, salvo quando a ferramenta correspondente estiver homologada sob contrato enterprise com controles administrativos. O fato de uma ferramenta ser gratuita ou estar instalada no computador corporativo não a torna aprovada.

## 4. Dados permitidos e proibidos em prompts

### Permitidos, quando necessários e em ferramenta aprovada

* Código e documentação corporativa sem dados pessoais desnecessários.
* Logs sanitizados.
* Dados fictícios ou sintéticos claramente identificados.
* Requisitos e regras de negócio sem dados pessoais adicionais.

### Proibidos, salvo exceção formal documentada

* Segredos, tokens, chaves, certificados e credenciais.
* Dados pessoais reais desnecessários à finalidade; dados sensíveis exigem avaliação específica.
* Informações confidenciais de clientes/parceiros cobertas por contrato.
* Código de terceiros sem direito claro de uso.
* Conteúdo cuja transferência viole lei, contrato ou obrigação regulatória.

## 5. Níveis de autonomia por criticidade

| Criticidade | Autonomia permitida | Controles mínimos |
|---|---|---|
| Baixa | 0 a 3, conforme caso | Isolamento, sem dados reais, revisão antes de promover |
| Média | 0 a 3 | DoD com IA, pipeline verde, revisão humana, dados minimizados |
| Alta | 0 a 2; nível 3 por exceção | Revisores qualificados, segurança, auditoria, rollback |
| Muito alta | caso a caso | Aprovação específica, segregação de funções, validação reforçada |

## 6. Responsabilidades

* **Autor:** usa ferramentas aprovadas, protege dados, entende o diff, verifica e declara uso relevante.
* **Tech lead/revisor:** garante revisão adequada, aderência à DoD e compreensão humana.
* **Segurança:** define controles, avalia riscos e investiga incidentes.
* **Jurídico/DPO:** avalia dados pessoais, contratos, IP e obrigações regulatórias.
* **Plataforma/ferramentas:** administra acesso, configuração, logs, custos e integrações.
* **Liderança:** aprova exceções, financia enablement e revisa eficácia da política.

## 7. Disclosure no PR

Quando IA participar materialmente da implementação, revisão ou teste, o PR deve declarar ferramenta/finalidade, verificação executada e limitações. Não é necessário declarar autocomplete trivial, mas é necessário declarar trabalho que altere design, implementação relevante, testes ou documentação.

## 8. Exceções

Exceções devem ser solicitadas antes do uso, com finalidade, dados envolvidos, controles, duração, responsável e plano de encerramento. Exceção não autoriza descumprimento de lei ou contrato.

## 9. Revisão periódica

Esta política será revisada a cada `[6/12]` meses e sempre que houver incidente relevante, mudança regulatória, alteração contratual material ou mudança significativa nas ferramentas.

| Versão | Data | Responsável | Resumo da alteração |
|---|---|---|---|
| 1.0 |  |  |  |

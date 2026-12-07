# Navegação
[< Anterior](03-padronizacao.md) | [Índice](README.md) | [Próximo >](05-evolucao-e-maturidade.md)

---


## Accountability e governança

O princípio central é simples: **quem faz o merge responde pelo código**. Ferramentas de IA podem produzir, revisar, testar e explicar, mas não assumem responsabilidade jurídica, operacional ou ética. Accountability não pode ser delegada a modelo, fornecedor ou bot.

### RACI de exemplo

| Atividade | Dev autor | Tech lead | Segurança | Jurídico/DPO | Plataforma |
|---|---|---|---|---|---|
| Implementar mudança com assistência | R/A | C | I | I | I |
| Revisar e aprovar PR | C | R/A | C | I | I |
| Definir ferramentas homologadas | I | C | C | C | R/A |
| Avaliar riscos de dados/LGPD | C | C | C | R/A | I |
| Manter pipeline SAST/SCA e secrets | I | C | C | I | R/A |
| Responder a incidente | R | A | C | I | C |
| Revisar política periodicamente | I | C | R | R | A |

Ajuste ao desenho real da organização. O importante é não deixar papel nenhum implícito.

### Autonomia por criticidade

| Criticidade do repositório | Autonomia permitida | Controles adicionais |
|---|---|---|
| Baixa — protótipos e material descartável | Agentes e geração ampla, sem dados reais | Isolamento, etiqueta de protótipo, revisão antes de promover |
| Média — aplicações internas | Agente supervisionado e PR assíncrono | DoD com IA, pipeline, revisão humana e dados minimizados |
| Alta — pagamentos, dados pessoais, regulação, operação crítica | IA assistiva e delegação restrita a tarefas bem delimitadas | Revisores qualificados, segurança, auditoria, rollback, aprovação adicional |
| Muito alta — segurança, criptografia, controles centrais | Caso a caso, geralmente sem delegação autônoma | Comitê/arquitetura/segurança, testes formais, segregação de funções |

### Riscos a governar

* **Segurança:** vulnerabilidades, dependências maliciosas, segredos e prompt injection.
* **IP/licenciamento:** origem de código, licenças de dependências, obrigações contratuais e indenização do fornecedor.
* **LGPD e dados em prompts:** dados pessoais só quando necessários, com base legal, minimização e ferramentas aprovadas. Dados sensíveis exigem avaliação ainda maior.
* **Retenção de dados do fornecedor:** prompts, código, logs e telemetria podem ter políticas distintas por plano e superfície. Verifique contrato e configuração.
* **Residência e transferência internacional:** relevantes em contextos regulados e contratos corporativos.
* **Auditabilidade:** capacidade de reconstruir quem pediu, quem aprovou, o que mudou e qual verificação ocorreu.

### Frameworks de referência

O [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10) oferece estrutura voluntária para gerenciar riscos de IA e promover uso confiável. A [ISO/IEC 42001:2023](https://www.iso.org/standard/42001) especifica requisitos para um sistema de gestão de inteligência artificial, aplicável a organizações que fornecem ou utilizam produtos/serviços baseados em IA.

Há uma distinção prática: governar **ferramentas internas de desenvolvimento assistido** não é idêntico a governar **produtos que colocam IA diante de clientes**. Há interseção — risco, dados, transparência, controles e melhoria contínua — mas o escopo, as obrigações e os impactos diferem. Não use um comitê genérico para fingir que ambos foram tratados.

### Política mínima

A política deve responder em linguagem operacional:

1. quais ferramentas são aprovadas para quais dados e repositórios;
2. o que nunca pode entrar em prompt;
3. níveis de autonomia permitidos;
4. responsabilidades de autor, revisor e aprovadores;
5. declaração de uso de IA no PR;
6. processo de exceção;
7. consequências e revisão periódica.

Use o modelo [politica-uso-ia.md](../../templates/politica-uso-ia.md).

> **Para o líder:** accountability precisa de nome, evidência e consequência. "A IA fez" nunca é explicação operacionalmente aceitável para um incidente.

### Pergunta para discussão

Se um incidente fosse causado por código gerado por agente hoje, sua organização conseguiria reconstruir quem delegou, quem revisou, quais testes rodaram e quem aprovou?


---

# Navegação
[< Anterior](03-padronizacao.md) | [Índice](README.md) | [Próximo >](05-evolucao-e-maturidade.md)

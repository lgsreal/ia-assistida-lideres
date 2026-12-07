# Navegação
[Índice](README.md) | [Próximo >](02-code-review-assistido.md)

---


## Velocidade sem controle

A IA reduz o custo de produzir código. Isso significa que mais código pode chegar mais rápido ao pipeline — incluindo código errado, duplicado, inseguro ou desnecessário. Quando a capacidade de escrita aumenta e a capacidade de verificação permanece igual, o gargalo migra para revisão, testes, integração e operação.

### Evidências que merecem atenção

* O [DORA 2024](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report) encontrou associação entre aumento de 25% na adoção de IA e redução estimada de 1,5% no throughput e 7,2% na estabilidade de entrega. Associação não prova causalidade simples, mas é um alerta: produtividade individual não garante desempenho do sistema.
* O [DORA 2025](https://dora.dev/research/2025/dora-report/) descreve IA como amplificador: ela amplifica forças de organizações saudáveis e disfunções de organizações fracas.
* O [Veracode 2025 GenAI Code Security Report](https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/) analisou tarefas de geração em mais de 100 modelos e reportou vulnerabilidades do OWASP Top 10 em 45% dos casos de teste. Isso não significa que 45% de todo código em produção será vulnerável; significa que, sem orientação de segurança, modelos frequentemente escolhem implementações inseguras.
* O estudo da [GitClear](https://www.gitclear.com/ai_assistant_code_quality_2025_research/), analisando centenas de milhões de linhas alteradas, observou crescimento de duplicação/copy-paste, aumento de churn e redução de reutilização. É uma análise observacional de tendências, mas coerente com o risco de gerar código mais rápido do que o design consegue absorver.

### Como a falha aparece operacionalmente

* PRs maiores e mais frequentes, com revisores cansados.
* Testes escritos depois ou gerados automaticamente sem intenção clara.
* Duplicação de lógica porque cada tarefa gera uma solução local.
* Vulnerabilidades triviais em validação, autenticação, SQL, criptografia e tratamento de erros.
* Deploys mais frequentes de mudanças mal compreendidas.
* Incidentes investigados por pessoas que não participaram da escrita e não entendem o código.

### O novo equilíbrio de capacidade

Se a escrita acelera, o líder deve investir proporcionalmente em:

1. tarefas menores e melhor especificadas;
2. testes automatizados significativos;
3. revisão com critérios e tamanho máximo;
4. pipeline de segurança (SAST, SCA, secrets, licenças);
5. documentação e contexto atualizados;
6. observabilidade e práticas de rollback.

> **Para o líder:** aumento de velocidade sem aumento de verificação é endividamento acelerado. Meça estabilidade e retrabalho junto com throughput — ou você estará financiando produção de defeitos.

### Pergunta para discussão

Se sua equipe passasse a gerar o dobro de código amanhã, qual controle quebraria primeiro: revisão, testes, segurança, deploy ou entendimento humano?


---

# Navegação
[Índice](README.md) | [Próximo >](02-code-review-assistido.md)

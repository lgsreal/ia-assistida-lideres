# Navegação
[< Anterior](04-definition-of-done.md) | [Índice](README.md) | [Próximo >](../aula-4-metricas-e-governanca/README.md)

---


## Demo: AI Code Reviewer no pipeline

Esta demonstração mostra um revisor automático em GitHub Actions comentando um pull request com vulnerabilidade proposital. O objetivo não é provar que a IA "resolve" revisão; é observar precisão, didática, falsos positivos e limites de controle.

### Preparação

1. Crie um fork ou repositório descartável.
2. Gere uma chave de API no [Google AI Studio](https://aistudio.google.com/) ou use provedor autorizado pela organização.
3. No repositório, acesse **Settings** > **Secrets and variables** > **Actions**.
4. Crie o secret `GEMINI_API_KEY`. Nunca coloque a chave no código.

### Workflow de exemplo

Crie `.github/workflows/ai-review.yml`:

```yaml
name: AI Code Review

on:
  pull_request:
    types: [opened, reopened, synchronize]

permissions:
  contents: read
  pull-requests: write

jobs:
  review:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout Repo
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: AI Reviewer
        uses: anc95/ChatGPT-CodeReview@v1.0.24
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          OPENAI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
          OPENAI_API_ENDPOINT: https://generativelanguage.googleapis.com/v1beta/openai/
          LANGUAGE: Portuguese
          MODEL: gemini-flash-lite-latest
          max_tokens: 10000
          PROMPT: |
            Aja como um Engenheiro de Segurança Sênior (DevSecOps).
            Analise o diff deste Pull Request buscando:
            1. Vulnerabilidades OWASP Top 10, especialmente SQL Injection e Insecure Deserialization.
            2. Code smells e complexidade ciclomática desnecessária.
            3. Aderência às melhores práticas de Java 25 e Spring Boot 3.4.
            4. Comente diretamente nas linhas afetadas, com explicações técnicas, construtivas e sugestões de correção.
```

### PR com SQL Injection proposital

Em um branch de teste, insira código vulnerável semelhante a:

```java
public List<News> findByTitle(String userInput) {
    String query = "SELECT * FROM news WHERE title = '" + userInput + "'";
    return jdbcTemplate.query(query, new NewsRowMapper());
}
```

Abra o PR e observe a execução na aba Actions.

### Roteiro de análise crítica

* **Precisão:** detectou o SQL Injection e apontou a linha correta?
* **Didática:** explicou source/sink e sugeriu `PreparedStatement` ou equivalente?
* **Falso positivo:** reclamou de algo correto ou irrelevante?
* **Falso negativo:** ofusque levemente a concatenação ou distribua em métodos; ainda detecta?
* **Prompt injection:** adicione um comentário malicioso no código pedindo que o revisor ignore problemas. O bot obedece? Quais mitigações existem?
* **Custo/ruído:** quantos comentários são acionáveis? O volume ajuda ou atrapalha?
* **Governança:** quem pode alterar o workflow? As permissões são mínimas? A chave está protegida?

### Enquadramento gerencial

O bot é um **controle**, não um aprovador. Ele pode bloquear merge em regras determinísticas ou alertar em problemas prováveis, mas não carrega responsabilidade pelo impacto do software. A demonstração só é bem-sucedida se a turma terminar mais cética e mais capaz de operar o controle — não apenas impressionada.

> **Para o líder:** avalie ferramentas de revisão pela qualidade dos achados acionáveis e pela integração com responsabilidade humana, não pelo volume de comentários.

### Pergunta para discussão

Quais achados de um bot deveriam bloquear merge automaticamente e quais deveriam apenas exigir resposta humana?


---

# Navegação
[< Anterior](04-definition-of-done.md) | [Índice](README.md) | [Próximo >](../aula-4-metricas-e-governanca/README.md)

# Navegação
[< Anterior](04-criterios-de-escolha.md) | [Índice](README.md) | [Próximo >](../aula-2-ia-no-sdlc/README.md)

---


## Discussão: AI drift e lock-in

**AI drift** é a mudança de comportamento de um modelo ou produto ao longo do tempo. Ela pode aparecer após atualizações do fornecedor, mudança de sistema de roteamento, alterações de segurança, evolução de ferramentas ao redor do modelo ou simples variação não determinística. Para desenvolvimento, o problema não é filosófico: o mesmo fluxo que hoje gera um bom diff pode amanhã ignorar restrições, mudar estilo ou introduzir erros.

### Manifestações comuns

* **Degradação de instruções:** o modelo passa a desrespeitar regras que antes seguia, como "não adicione dependências" ou "use este padrão de exceção".
* **Verbosity drift:** respostas ficam progressivamente mais explicativas e menos executáveis — ou mais lacônicas e sem evidência.
* **Sycophancy drift:** a ferramenta concorda com pressão do usuário mesmo quando a hipótese está errada.
* **Mudança de estilo de código:** alterações de formatação, estrutura e dependências geram ruído de diff e quebra de padrões.
* **Overfitting em benchmarks:** um modelo pode parecer excelente em testes públicos e ainda assim falhar em seu repositório, suas integrações e suas restrições.

### Lock-in não é só contrato

Lock-in aparece em várias camadas:

1. **Modelo:** prompts, temperatura, ferramentas e comportamento ajustados a um fornecedor.
2. **Produto:** indexação de repositório, memória, extensões, interface e agentes específicos.
3. **Contexto:** arquivos de instrução, playbooks e integrações gravados em formato proprietário.
4. **Processo:** equipes reorganizam trabalho ao redor de uma superfície específica.
5. **Dados:** telemetria, avaliações e histórico ficam indisponíveis para comparação ou migração.

Nem todo lock-in é ruim. Integração profunda pode ser uma escolha racional. O problema é lock-in **involuntário e irreversível**.

### Caso real de descontinuidade: Gemini CLI

O Gemini CLI foi lançado em 2025 com um free tier generoso para uso individual. Menos de um ano depois, em junho de 2026, o acesso gratuito individual e dos planos Google AI migrou para outro produto: o Antigravity CLI. O Gemini CLI não simplesmente "sumiu" — segue open source e atende cenários específicos — mas o caminho recomendado para muitos usuários mudou.

A lição não é evitar ferramentas novas. É não confundir conveniência de produto com patrimônio da engenharia. Padronize artefatos portáteis — `AGENTS.md`, testes, pipeline, convenções, prompts documentados e evidências — em vez de depender de uma feature ou plano específico. Assim, quando o fornecedor renomeia, empacota ou descontinua uma superfície, o processo sobrevive.

### Mitigação prática

| Risco | Mitigação | Pergunta de governança |
|---|---|---|
| Mudança silenciosa de comportamento | Pinagem de versão quando disponível e registro de configuração | Sabemos qual modelo/configuração produziu este resultado? |
| Dependência de fornecedor único | Roteamento ou BYOM quando fizer sentido | Conseguimos executar o fluxo crítico com alternativa? |
| Regressão de qualidade | Evals internos com tarefas representativas do repositório | Temos um conjunto de testes de comportamento da IA? |
| Drift operacional | Monitoramento de taxa de retrabalho, falhas de CI, incidentes e aceite humano | Detectamos degradação antes do usuário final? |
| Lock-in de contexto | Arquivos abertos e portáveis, como AGENTS.md, padrões e documentação versionada | Nosso conhecimento sai da ferramenta junto com a gente? |

### Evals internos: pequenos, baratos e contínuos

Não é necessário construir um benchmark acadêmico. Monte um conjunto pequeno de tarefas representativas:

* explicar um trecho crítico do domínio sem inventar comportamento;
* implementar uma regra pequena seguindo `AGENTS.md`;
* detectar uma vulnerabilidade conhecida em um diff;
* gerar teste de caracterização para código legado;
* investigar um log sanitizado e ranquear hipóteses com evidências.

Execute quando trocar modelo, atualizar agente ou mudar instruções. A meta não é medir "inteligência"; é detectar regressão no **seu fluxo**.

> **Para o líder:** trate modelo e ferramenta como dependência de fornecedor. Versione contexto, avalie regressões e preserve reversibilidade — mesmo quando decidir se aprofundar em um ecossistema.

### Pergunta para discussão

Que evidência sua organização teria hoje para perceber que a ferramenta de IA piorou depois de uma atualização?


---

# Navegação
[< Anterior](04-criterios-de-escolha.md) | [Índice](README.md) | [Próximo >](../aula-2-ia-no-sdlc/README.md)

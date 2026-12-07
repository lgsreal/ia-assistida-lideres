# Navegação
[< Anterior](03-geracao-de-codigo.md) | [Índice](README.md) | [Próximo >](05-testes-e-documentacao.md)

---


## Refatoração e modernização assistidas

Modernizar não é apenas atualizar versão de biblioteca. É transformar sistemas rígidos em sistemas que possam evoluir com menor risco. A IA é particularmente útil porque combina leitura ampla, paciência mecânica e capacidade de propor transformações em lote — mas também pode criar uma colcha de retalhos se não houver arquitetura e testes.

### Estratégias de transformação

| Estratégia | O que muda | Quando usar | Risco principal |
|---|---|---|---|
| Replatform | Runtime, infraestrutura ou empacotamento, com poucas mudanças internas | Sair de plataforma obsoleta rapidamente | Carregar problemas de design para a nova plataforma |
| Refactor | Estrutura interna sem alterar comportamento externo | Reduzir dívida técnica e preparar evolução | Mudança acidental de comportamento |
| Re-architect | Desenho macro, fronteiras e integrações | Quando arquitetura atual impede velocidade/escala | Grande reescrita, perda de conhecimento e escopo sem fim |

### Técnicas que a IA executa bem sob supervisão

* **DRY:** detectar duplicação em arquivos distintos e propor abstrações.
* **KISS:** simplificar lógicas densas e reduzir sofisticação desnecessária.
* **YAGNI:** identificar funcionalidades especulativas e ramificações nunca usadas.
* **Código morto:** mapear métodos/classes sem chamadas e preparar remoção segura.
* **Decoupling:** separar regras de domínio de controllers, persistência e frameworks.
* **Modernização sintática:** trocar construções verbosas por recursos modernos da linguagem.

### Antes de refatorar: testes de caracterização

Refatorar sem testes é apenas reorganizar risco. O primeiro passo em código legado deve ser capturar comportamento atual — mesmo quando ele é estranho ou contém bugs conhecidos. Esses testes criam o *baseline* de paridade funcional.

Fluxo seguro:

1. Executar e observar o sistema.
2. Gerar testes de caracterização para fluxos críticos.
3. Revisar se os testes expressam comportamento real, não desejo.
4. Refatorar em passos pequenos.
5. Rodar a suíte e comparar saídas.
6. Só depois alterar comportamento intencionalmente, em commit separado e explicado.

### Prompts úteis de demonstração

Adaptados dos projetos de exemplo do material base, como [aircompany](https://github.com/lgsreal/aircompany) e [fowler-refactoring](https://github.com/lgsreal/fowler-refactoring):

> "Analise os serviços principais e, como não existem testes automatizados, gere uma suíte de testes de caracterização que cubra o fluxo crítico atual. Preciso deste baseline antes de modernizar o código."

> "Identifique code smells arquiteturais e pontos onde lógica de negócio está misturada com persistência. Liste riscos de refatoração e proponha uma ordem incremental."

> "Refatore para isolar regras de validação em serviços de domínio puros, mantendo paridade funcional. Não altere endpoints nem comportamento observável."

### O paradoxo da modernização

Se a IA refatora automaticamente, por que o custo de manutenção continua alto? Duas respostas importam:

* **Architectural drift:** a IA melhora arquivos locais, mas pode não preservar o desenho macro. Sem direção arquitetural, cada refatoração é localmente razoável e globalmente incoerente.
* **Conhecimento perdido:** se ninguém entende o comportamento original e a ferramenta migra sozinha, o time passa a ser refém do sistema e da ferramenta. Modernização deve aumentar compreensão, não apenas trocar sintaxe.

> **Para o líder:** financie primeiro testes de caracterização e direção arquitetural. Refatoração assistida sem baseline é transferência de risco para produção.

### Pergunta para discussão

Seu sistema legado mais crítico tem baseline suficiente para uma modernização assistida? Quem ainda entende as regras que ele implementa?


---

# Navegação
[< Anterior](03-geracao-de-codigo.md) | [Índice](README.md) | [Próximo >](05-testes-e-documentacao.md)

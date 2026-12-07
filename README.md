# Engenharia de Software com IA Assistida para Líderes

![License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)
![Status](https://img.shields.io/badge/Status-WIP-yellow.svg)

> Material de MBA para líderes que precisam decidir, cobrar e governar o uso de Inteligência Artificial na engenharia de software — com estratégia, controles e prática suficiente para transformar produtividade local em resultado organizacional.

---

## Trilha de Aprendizado

| Encontro | Aula | Tema | Conteúdo-chave |
| :---: | :--- | :--- | :--- |
| **1** | [**Aula 1**](encontro-1/aula-1-categorias-de-ferramentas/README.md) | Categorias de ferramentas de IA assistida | Copilot, Codex, Claude Code, Antigravity, autonomia x controle, critérios de escolha e lock-in |
| **1** | [**Aula 2**](encontro-1/aula-2-ia-no-sdlc/README.md) | IA no SDLC | Geração de código, refatoração, testes, documentação e troubleshooting |
| **1** | [**Lab 1**](encontro-1/lab-1-do-requisito-ao-pr/README.md) | Do requisito ao PR com IA | Requisito, testes de caracterização, troubleshooting, refatoração e documentação |
| **2** | [**Aula 3**](encontro-2/aula-3-qualidade-e-controle/README.md) | Qualidade e controle | Code review assistido, testes automatizados e definition of done |
| **2** | [**Aula 4**](encontro-2/aula-4-metricas-e-governanca/README.md) | Métricas e governança | Pilotos, padronização, accountability e evolução |
| **2** | [**Lab 2**](encontro-2/lab-2-desenhando-o-piloto/README.md) | Desenhando o piloto de IA da sua organização | Ferramenta, hipótese, métricas, governança e pitch executivo |

## Formato

A disciplina está organizada em **2 encontros presenciais ou síncronos** de aproximadamente **4h15 cada**: cerca de **3h15 de conteúdo com intervalo** e **1h de laboratório** por encontro. O desenho alterna exposição, discussão executiva e demonstrações curtas. A proposta não é formar programadores, mas líderes capazes de avaliar ferramentas, desenhar pilotos, definir controles e interpretar evidências.

## Templates para líderes

O diretório [templates/](templates/README.md) reúne artefatos prontos para adaptação:

* [Matriz de avaliação de ferramentas](templates/matriz-avaliacao-ferramentas.md)
* [AGENTS.md de referência](templates/AGENTS.md)
* [Definition of Done com IA](templates/definition-of-done-ia.md)
* [Checklist de code review com IA](templates/checklist-code-review-ia.md)
* [Canvas de piloto](templates/canvas-piloto.md)
* [Scorecard de métricas](templates/scorecard-metricas.md)
* [Política de uso de IA](templates/politica-uso-ia.md)

## Slides das aulas

Os decks em PowerPoint usam o template institucional e são gerados por `slides/build_slides.py`:

* [Aula 1 — Categorias de ferramentas de IA assistida](slides/aula-1-categorias-de-ferramentas.pptx)
* [Aula 2 — IA no SDLC](slides/aula-2-ia-no-sdlc.pptx)
* [Aula 3 — Qualidade e controle](slides/aula-3-qualidade-e-controle.pptx)
* [Aula 4 — Métricas e governança](slides/aula-4-metricas-e-governanca.pptx)

Para regenerar a partir da raiz do repositório: `python slides/build_slides.py` (requer as dependências de `slides/requirements.txt`).

## Pré-requisitos

* Noção de ciclo de vida de software, agilidade e fluxo de pull requests.
* Conta Google pessoal (`@gmail.com`, 18+) — requisito recomendado: dá acesso gratuito ao Gemini (chat), Google Antigravity e Jules. ChatGPT ou Claude podem ser usados como alternativas de chat. Atenção: contas Google Workspace corporativas recebem apenas uma cota inicial limitada e não servem como caminho recomendado para os labs individuais.
* Opcional para as trilhas técnicas pagas ou corporativas: conta GitHub e acesso a GitHub Copilot, OpenAI Codex, Claude Code ou outra ferramenta homologada.

## Ferramentas gratuitas usadas nos labs

| Ferramenta | O que dá no free | Onde usamos |
|---|---|---|
| Google Antigravity | App, CLI, extensões e SDK; background agents, subagentes, browser use e tarefas agendadas; cota base de agente renovada semanalmente; Tab completions ilimitados; modelo Gemini 4 Hydrogen | Lab 1, Trilha B; opção para gerar PR no Lab 2 |
| Gemini no chat | Assistente de chat para requisitos, troubleshooting, testes e documentação | Lab 1, Trilha A |
| Jules | Agente assíncrono sobre repositório GitHub; 15 tarefas por 24h e 3 concorrentes | Lab 1, Trilha C opcional |
| Google AI Studio | Chave gratuita da API Gemini para experimentos controlados | Demo do AI Code Reviewer na Aula 3 |

*Limites verificados em dez/2026; mudam com frequência. Para uso corporativo, a decisão deve considerar a oferta enterprise e seus controles, não o free tier individual.*

## Referências consolidadas

### Evidências sobre produtividade, qualidade e experiência

* [METR — Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
* [Peng et al. — The Impact of AI on Developer Productivity: Evidence from GitHub Copilot](https://arxiv.org/abs/2302.06590)
* [DORA — Accelerate State of DevOps Report 2024](https://dora.dev/research/2024/dora-report/)
* [DORA — State of AI-assisted Software Development 2025](https://dora.dev/research/2025/dora-report/)
* [DORA — AI Capabilities Model](https://services.google.com/fh/files/misc/2025_dora_ai_capabilities_model.pdf)
* [Veracode — 2025 GenAI Code Security Report](https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/)
* [GitClear — AI Copilot Code Quality: 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research/)
* [Forsgren et al. — The SPACE of Developer Productivity](https://queue.acm.org/doi/10.1145/3454122.3454124)
* [Noda et al. — DevEx: What Actually Drives Productivity](https://queue.acm.org/doi/10.1145/3595878)

### Engenharia de prompt e contexto

* [Guia de Engenharia de Prompt](https://www.promptingguide.ai/pt)
* [Prompt Engineering Overview — Claude Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
* [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
* [Livro de Engenharia de Prompt para Devs](https://www.casadocodigo.com.br/products/livro-engenharia-de-prompt)

### Governança e referências amplas

* [NIST AI Risk Management Framework 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10)
* [ISO/IEC 42001:2023 — AI management systems](https://www.iso.org/standard/42001)
* [Lei nº 13.709/2018 — LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
* [Stanford HAI — AI Index Report 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report)

### Documentação de instruções e agentes

* [GitHub Copilot — instruções customizadas de repositório](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
* [Claude Code — memória e CLAUDE.md](https://code.claude.com/docs/en/memory)
* [Claude Code — GitHub Actions](https://code.claude.com/docs/en/github-actions)
* [OpenAI Codex — AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
* [Google Antigravity — Pricing](https://antigravity.google/pricing/)
* [Google Antigravity — FAQ](https://antigravity.google/docs/faq/)
* [Google Antigravity — Remote Agents](https://antigravity.google/docs/remote-agents/)
* [Gemini Code Assist — depreciação da edição para indivíduos](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals)
* [Google Antigravity — Quickstart](https://antigravity.google/docs/getting-started/)
* [Google Antigravity — Planos](https://antigravity.google/docs/plans/)
* [Google Antigravity — Regras](https://antigravity.google/docs/rules/)
* [Google Antigravity — Contas Google Workspace](https://antigravity.google/docs/workspace/)
* [Gemini CLI — transição para Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity)
* [Jules — limites de uso](https://jules.google/docs/usage-limits/)

Baseado em: [AI-Driven Development](https://github.com/lgsreal/ai-driven-dev).

## Autor

**Prof. MSc. Luiz Real**
* [LinkedIn](https://www.linkedin.com/in/lgsreal/)
* Dúvidas? Entre em contato pelo LinkedIn.

---
*Licenciado sob [CC BY 4.0](LICENCE).*

# AGENTS.md — projeto legado de pedidos

Este projeto é um exercício de engenharia assistida. O código em `pedidos.py` é intencionalmente legado e contém um bug reproduzível. Não "corrija" nada sem antes criar testes de caracterização ou explicar a evidência do bug.

## Contexto

* Tipos de cliente: 1 = comum, 2 = VIP, 3 = corporativo.
* O erro registrado em `logs/erro-producao.log` usa o cupom inexistente `BEMVINDO10`.
* O log contém dados fictícios que devem ser mascarados antes de serem enviados a ferramentas externas.

## Comandos

```bash
# validar sintaxe
python3 -m py_compile pedidos.py

# reproduzir o bug conhecido; esperado KeyError: 'BEMVINDO10'
python3 pedidos.py

# executar testes depois que os alunos os criarem
pytest
```

## Restrições

* Não adicionar dependências além de `pytest`.
* Não usar dados reais de clientes.
* Separar correção do bug existente da implementação da nova regra VIP.
* Fazer mudanças pequenas e explicar verificação executada.

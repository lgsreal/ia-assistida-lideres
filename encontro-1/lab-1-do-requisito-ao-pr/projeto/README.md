# Projeto legado de pedidos

Este projeto simula um pequeno módulo legado de cálculo de pedidos em Python 3. Ele recebe itens, tipo de cliente, cupom e região de entrega, calculando subtotal, desconto, frete e total. O código foi escrito há anos por diferentes pessoas: os nomes são ruins, as regras estão espalhadas e não existem testes automatizados.

O suporte informa que os tipos de cliente são: 1 = comum, 2 = VIP e 3 = corporativo. O suporte também reportou erro em produção ao processar um pedido com cupom. O log está em [logs/erro-producao.log](logs/erro-producao.log) e contém dados fictícios que devem ser tratados como sensíveis no exercício de sanitização.

## Como rodar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
python3 pedidos.py
```

Não há testes iniciais. `python3 pedidos.py` executa um pedido de demonstração e reproduz o erro registrado no log.

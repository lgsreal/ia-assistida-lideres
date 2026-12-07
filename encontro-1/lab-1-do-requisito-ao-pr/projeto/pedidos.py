"""Módulo legado de cálculo de pedidos para exercícios de caracterização, troubleshooting e refatoração."""
CUPONS = {
    "BLACK10": {"tipo": "percentual", "valor": 10, "ativo": True},
    "FRETE0": {"tipo": "frete", "valor": 0, "ativo": True},
    "VOLTA20": {"tipo": "fixo", "valor": 20, "ativo": False},
}
LIMITE_FRETE_GRATIS = 300.0

def subtotal(itens):
    total = 0.0
    for item in itens:
        total += item["preco"] * item["qtd"]
    return total

def tipo_cliente_valido(t):
    return t in (1, 2, 3)

def frete(t, valor, regiao):
    if valor >= LIMITE_FRETE_GRATIS:
        return 0.0
    if regiao == "capital":
        return 12.9
    if regiao == "interior":
        return 19.9
    return 29.9

def calc(v, t, c):
    # v = subtotal, t = tipo de cliente, c = cupom
    if not tipo_cliente_valido(t):
        raise ValueError("tipo de cliente invalido")
    if t == 1:
        desc = v * 0.0
    elif t == 2:
        desc = v * 0.05
    else:
        desc = v * 0.02
    cupom_desc = 0.0
    frete_gratis_cupom = False
    if c is not None:
        regra = CUPONS[c]
        if regra["ativo"]:
            if regra["tipo"] == "percentual":
                cupom_desc = v * regra["valor"] / 100.0
            elif regra["tipo"] == "fixo":
                cupom_desc = regra["valor"]
            elif regra["tipo"] == "frete":
                frete_gratis_cupom = True
    if desc + cupom_desc > v:
        total_desc = v
    else:
        total_desc = desc + cupom_desc
    return v - total_desc, total_desc, frete_gratis_cupom

def processar_pedido(pedido):
    v = subtotal(pedido["itens"])
    base, desconto, frete_gratis_cupom = calc(
        v,
        pedido["cliente"]["tipo"],
        pedido.get("cupom"),
    )
    valor_frete = frete(pedido["cliente"]["tipo"], v, pedido.get("regiao", "outra"))
    if frete_gratis_cupom:
        valor_frete = 0.0
    total = base + valor_frete
    return {
        "subtotal": round(v, 2),
        "desconto": round(desconto, 2),
        "frete": round(valor_frete, 2),
        "total": round(total, 2),
    }

def pedido_demonstracao():
    return {
        "id": "PED-90412",
        "cliente": {
            "tipo": 2,
            "nome": "Ana Silva Ficticia",
            "email": "ana.silva.ficticia@example.com",
            "cpf": "529.982.247-25",
        },
        "cupom": "BEMVINDO10",
        "regiao": "capital",
        "itens": [
            {"sku": "ABC-1", "preco": 129.9, "qtd": 2},
            {"sku": "XYZ-9", "preco": 49.5, "qtd": 1},
        ],
    }

if __name__ == "__main__":
    print(processar_pedido(pedido_demonstracao()))

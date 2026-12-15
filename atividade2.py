def calcular_desconto(valor_produto, porcentagem_desconto):
    desconto = valor_produto * (porcentagem_desconto / 100)
    valor_final = valor_produto - porcentagem_desconto
    return valor_final

preco_vestido = calcular_desconto(89.90, 20)
print(f"Vestido com 20% de desconto!: R$ {preco_vestido}")

preco_bolsa = calcular_desconto(80.00, 15)
print(f"Bolsa com 15% de desconto!: R$ {preco_bolsa}")

preco_perfume = calcular_desconto(150.00, 30)
print(f"Perfume com 30% de desconto!: R$ {preco_perfume}")
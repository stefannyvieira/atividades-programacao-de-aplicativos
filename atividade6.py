def calcular_frete(valor, regiao):
    if valor >= 200:
        return 0.0
    elif regiao == "SE":
        return 15.0
    elif regiao == "S" or regiao == "CO":
        return 20.0
    elif regiao == "NE" or regiao == "N":
        return 30.0
    
print(calcular_frete(150, "SE")) 
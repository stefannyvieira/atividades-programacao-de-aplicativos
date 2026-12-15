def saudar(nome, periodo):
    periodo = "Dia"
    if periodo == "manha":
        saudacao = "Bom dia"
    elif periodo == "tarde":
        saudacao = "Boa tarde"
    elif periodo == "noite":
        saudacao = "Boa noite"
    else:
        saudacao = "Bom dia"
        return f"{saudacao}, {nome}!" 
    
print(saudar("Ana", "manha "))

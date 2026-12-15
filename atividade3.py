def avaliar_media(nome, nota1, nota2, nota3, nota4):
    media = (nota1 + nota2 + nota3 + nota4) / 4
    
    if media >= 6.0:
        situacao = "Aprovado"
    elif media >= 4.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
        
    return f"Aluno: {nome} - Situação: {situacao}"

print(avaliar_media("Ana", 7.0, 8.0, 6.5, 5.5)) 
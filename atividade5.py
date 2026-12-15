def filtrar_pares(numeros):
    return [num for num in numeros if num % 2 == 0]

lista = [1, 4, 7, 10, 13, 16]
resultado = filtrar_pares(lista)
print(resultado)  
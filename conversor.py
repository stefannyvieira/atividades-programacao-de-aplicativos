#Função para converter celsius para fahrenheit
def celsius_para_fahrenheit(c):
    return ( c * 9/5) + 32

#Função para converter quilômetros em milhas
def km_para_milhas(km):
    return km * 0.621371

#Função para converter quilogramas em libras
def kg_para_libras(kg):
    return kg * 2.20462

#Menu principal
while True:
    print("/n --- Conversor de unidades ---")
    print("1 - Celsius para Fahrenheit")
    print("2 - Quilômetros para Milhas")
    print("3 - Quilogramas para Libras")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(valor)
        print(f"Resultado: {resultado} °F")
    elif opcao == "2":
        valor = float(input("Digite em quilômetros: "))
        resultado = km_para_milhas(valor)
        print(f"Resultado: {resultado} milhas")
    elif opcao == "3":
        valor = float(input("Digite em quilogramas: "))
        resultado = kg_para_libras(valor)
        print(f"Resultado: {resultado} libras") 
    elif opcao == "4":
        print("Programa Encerrado!")
        break
    else:
        print("Opção inválid. Tente novamente")

    
        
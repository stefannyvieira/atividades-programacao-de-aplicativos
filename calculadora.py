def somar(a, b): 
    return a + b
def subtrair(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0: return "Erro: Não é possível dividir por zero"
    return a / b

while True:
    op = input("Operações da calculadora(+-*/) ou 0 para sair: ")
    if op == "0": break
    a = float(input("Digite o primeiro número: "))
    b = float(input("Num 2: "))
    if op == "+":
        print(f"Soma - Resultado: {somar(a, b)}/n")
    elif op == "-":
         print(f"Subtração - Resultado: {subtrair(a, b)}/n")
    elif op == "*":
         print(f"Multiplicação - Resultado: {multiplicar(a, b)}/n")
    elif op == "/":
         print(f"Divisão- Resultado: {dividir(a, b)}/n")
    else: 
        print("Operação inválida!")
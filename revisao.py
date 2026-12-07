nome = "Ana"
idade = 20
nota = 9.8  #float
aprovado = True #bool

print(f"Nome: {nome}, Idade: {idade}, Nota: {nota}, Situação: {aprovado}")

for i in range (1,11):
    print(f"5 X {i} = {5*i}")
    if i == 5:
        continue

soma = 0
while True:
    n = int(input("Digite o valor para somar: "))
    soma += 1
    print("Soma total: ", soma)
    if soma >= 100:
        break

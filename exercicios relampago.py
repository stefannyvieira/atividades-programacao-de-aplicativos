# Par ou Ímpar
num = int(input("Digite um número: "))
if num % 2 == 0:
  print("Par!")
else:
    print("Ímpar!")

#Multiplos de 3
for i in range(1,51):
   if i % 3 == 0:
    print(f"Múltiplos de 3: {i}")

#Média de notas
nota= float(input("Digite sua primeira nota: "))
nota1= float(input("Digite a segunda nota: "))
nota2= float(input("Digite a terceira nota: "))
nota3= float(input("Digite a quarta nota: "))

total = nota + nota1+ nota2 + nota3
media = total / 4

print(f"Média = {media}")

if media >= 7:
  print("Aprovado")
elif media >= 5:
   print("Recuperação")
else:
    print("Reprovado")
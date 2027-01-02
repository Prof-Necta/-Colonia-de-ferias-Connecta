# 5.3 — Tabuada
# Leia um número e mostre a tabuada de multiplicação dele, de 1 a 10.

# Escreva sua solução abaixo:
num = int(input("Digite um número para ver sua tabuada: "))
print(f"Tabuada de {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
else:
    print("Fim da tabuada.")
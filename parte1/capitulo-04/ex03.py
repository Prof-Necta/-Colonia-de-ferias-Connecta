# 4.3 — Maior de dois números
# Leia dois números inteiros e mostre o maior. Se forem iguais, avise.

# Escreva sua solução abaixo:
num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))
if num1 > num2:
    print(f"O maior número é: {num1}")
elif num2 > num1:
    print(f"O maior número é: {num2}")
else:
    print("Os números são iguais.")
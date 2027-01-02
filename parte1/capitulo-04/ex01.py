# 4.1 — Par ou ímpar
# Faça um programa que leia um número inteiro e diga se ele é par ou ímpar.

# Escreva sua solução abaixo:
num = int(input("Digite um número inteiro: "))
if num % 2 == 0:
    print(f"O número {num} é par.")
else:
    print(f"O número {num} é ímpar.")
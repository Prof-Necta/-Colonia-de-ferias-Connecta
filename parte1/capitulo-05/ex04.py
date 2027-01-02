# 5.4 — Soma de 1 a N
# Leia um número N e mostre a soma de todos os números de 1 até N, usando um acumulador.

# Escreva sua solução abaixo:
n = int(input("Digite um número N: "))
soma = 0
for i in range(1, n + 1):
    soma = i + soma
else:
    print(f"A soma de todos os números de 1 até {n} é: {soma}")
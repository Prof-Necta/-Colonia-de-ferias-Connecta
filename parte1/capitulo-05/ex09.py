# 5.9 — Maior e menor
# Pergunte quantos números serão digitados, leia todos e mostre o maior e o menor.
# Não use listas: compare cada número com o maior e o menor encontrados até aquele momento.

# Escreva sua solução abaixo:
total_numeros = int(input("Quantos números você deseja digitar? "))
if total_numeros <= 0:
    print("Você deve digitar pelo menos um número.")
else:
    maior = None
    menor = None
    for i in range(total_numeros):
        numero = int(input(f"Digite o {i + 1}º número: "))
        if maior is None or numero > maior:
            maior = numero
        if menor is None or numero < menor:
            menor = numero
    print(f"O maior número digitado foi: {maior}")
    print(f"O menor número digitado foi: {menor}")
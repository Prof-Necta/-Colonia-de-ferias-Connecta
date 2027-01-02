# 5.8 — Some até o zero
# Leia números até a pessoa digitar 0. No final, mostre quantos números foram digitados (sem contar o zero) e a soma deles.

# Escreva sua solução abaixo:
total_digitados = 0
soma = 0
numero = int(input("Digite um número (ou 0 para sair): "))
while numero != 0:
    total_digitados += 1
    soma += numero
    numero = int(input("Digite um número (ou 0 para sair): "))
print(f"Total de números digitados: {total_digitados}")
print(f"Soma dos números: {soma}")
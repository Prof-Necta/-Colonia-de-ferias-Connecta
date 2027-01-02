# 6.5 — Pares de um lado, ímpares do outro
# Comece com numeros = [3, 8, 15, 22, 7, 10]. Crie duas listas vazias e separe os números pares e os ímpares.

numeros = [3, 8, 15, 22, 7, 10]

# Escreva sua solução abaixo:
pares = []
impares = []
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print("Números pares:", pares)
print("Números ímpares:", impares)
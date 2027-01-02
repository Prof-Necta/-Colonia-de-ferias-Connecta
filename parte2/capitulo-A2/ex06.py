# A2.6 — Listas em uma linha
# Comece com numeros = [3, 8, 15, 22, 7, 10].
# Crie três listas: os quadrados de 1 a 10, os números pares de numeros e o dobro desses pares.
# Faça primeiro com for e append(). Depois, reescreva cada uma como list comprehension.

numeros = [3, 8, 15, 22, 7, 10]

# Escreva sua solução abaixo:
quadrados_1_a_10 = []
for i in range(1, 11):
    quadrados_1_a_10.append(i ** 2)
print("Quadrados de 1 a 10:", quadrados_1_a_10)


numeros_pares = []
for n in numeros:
    if n % 2 == 0:
        numeros_pares.append(n)
print("Números pares:", numeros_pares)



dobro_dos_pares = []
for n in numeros_pares:
    dobro_dos_pares.append(n * 2)
print("Dobro dos números pares:", dobro_dos_pares)



# List comprehensions
quadrados_1_a_10 = [i ** 2 for i in range(1, 11)]
numeros_pares = [n for n in numeros if n % 2 == 0]
dobro_dos_pares = [n * 2 for n in numeros_pares]

print("\nList comprehensions:")
print("Quadrados de 1 a 10:", quadrados_1_a_10)
print("Números pares:", numeros_pares)
print("Dobro dos números pares:", dobro_dos_pares)
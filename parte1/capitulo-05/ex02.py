# 5.2 — Só os pares
# Mostre os números pares de 1 a 20 com for e range(). Use o % para descobrir se cada número é par.

# Escreva sua solução abaixo:
print("Números pares de 1 a 20:")
for num in range(1, 21):
    if num % 2 == 0:
        print(num)
else:
    print("Fim da lista de números pares.")
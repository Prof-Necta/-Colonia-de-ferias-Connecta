# A3.3 — Menor e maior de uma vez
# Crie a função min_max(numeros), que percorre a lista uma vez só (sem min() nem max()) e devolve uma tupla com o menor e o maior número.
# Teste com duas listas.

# Escreva sua solução abaixo:
def min_max(numeros):
    if not numeros:
        return None
    menor = maior = numeros[0]
    for n in numeros:
        if n < menor:
            menor = n
        if n > maior:
            maior = n
    return (menor, maior)

print("Digite uma lista de números separados por ponto-vírgula:")
entrada = input()
numeros = [float(x) for x in entrada.split(';')]

print("Menor e maior número:", min_max(numeros))

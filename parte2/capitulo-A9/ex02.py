# A9.2 — Quantas comparações?
# Adapte a busca linear e a busca binária para devolverem uma tupla (posição, comparações).
# Crie a lista com os números pares de 2 a 2000 (list(range(2, 2001, 2))) e compare as duas buscas para os alvos 2, 1000, 1998 e 7.

# Escreva sua solução abaixo:
def busca_linear(lista, alvo):
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i] == alvo:
            return (i, comparacoes)
    return (-1, comparacoes)

def busca_binaria(lista, alvo):
    comparacoes = 0
    esquerda, direita = 0, len(lista) - 1
    while esquerda <= direita:
        comparacoes += 1
        meio = (esquerda + direita) // 2
        if lista[meio] == alvo:
            return (meio, comparacoes)
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return (-1, comparacoes)

pares = list(range(2, 2001, 2))
alvos = [2, 1000, 1998, 7]

for alvo in alvos:
    lin = busca_linear(pares, alvo)
    bin_ = busca_binaria(pares, alvo)
    print(f"Alvo {alvo:>4} | Linear: {lin} | Binária: {bin_}")
# A9.4 — Ranking com selection sort
# Ordene a lista pelos pontos, do maior para o menor, com selection sort feito por você (sem sort() nem sorted()), e mostre o pódio.

ranking = [("Duda", 12), ("Enzo", 30), ("Lara", 25), ("Mia", 18)]

# Escreva sua solução abaixo:

def selection_sort(lista):
    n = len(lista)
    for i in range(n):
        indice_maior = i
        for j in range(i + 1, n):
            if lista[j][1] > lista[indice_maior][1]:
                indice_maior = j
        lista[i], lista[indice_maior] = lista[indice_maior], lista[i]

selection_sort(ranking)
print(ranking)
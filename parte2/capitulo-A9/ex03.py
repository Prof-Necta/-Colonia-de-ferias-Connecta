# A9.3 — Bubble sort decrescente
# Crie a função bubble_sort(lista), que ordena a lista do maior para o menor, mostrando a lista depois de cada passada.
# Se uma passada inteira acontecer sem nenhuma troca, pare o algoritmo. Teste com [5, 8, 3, 9, 1].

# Escreva sua solução abaixo:
def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        trocou = False
        for j in range(0, n-i-1):
            if lista[j] < lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
                trocou = True
        print(f"Passada {i+1}: {lista}")
        if not trocou:
            break

# Testando a função bubble_sort
numeros = [5, 8, 3, 9, 1]
print (f"{bubble_sort(numeros)}")
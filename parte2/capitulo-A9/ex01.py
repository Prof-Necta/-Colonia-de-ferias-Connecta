# A9.1 — Achados e perdidos
# Crie a função buscar(lista, alvo), que devolve a posição do item (ou -1) sem usar index() nem in.
# Leia o nome do objeto e mostre o resultado. Depois, crie buscar_todos(lista, alvo), que devolve uma lista com todas as posições.

objetos = ["mochila", "boné", "garrafa", "casaco", "boné"]

# Escreva sua solução abaixo:
def buscar(lista, alvo):
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i
    return -1

def buscar_todos(lista, alvo):
    posicoes = []
    for i in range(len(lista)):
        if lista[i] == alvo:
            posicoes.append(i)
    return posicoes

# Testando a função buscar
nome_objeto = input("Digite o nome do objeto que deseja buscar: ")
posicao = buscar(objetos, nome_objeto)
print(f"O objeto '{nome_objeto}' está na posição {posicao}.")

# Testando a função buscar_todos
posicoes = buscar_todos(objetos, nome_objeto)
print(f"O objeto '{nome_objeto}' está nas posições: {posicoes}")
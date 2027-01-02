# 6.2 — Lista de desejos
# Comece com uma lista vazia, leia 4 desejos para o ano que vem com append() e mostre a lista numerada, usando range(len(...)).

# Escreva sua solução abaixo:
lista_de_desejos = []
for i in range(4):
    desejo = input(f"Digite o desejo {i + 1}: ")
    lista_de_desejos.append(desejo)

print("Lista de desejos:")
for i in range(len(lista_de_desejos)):
    print(f"{i + 1}- {lista_de_desejos[i]}")
# A4.1 — Cardápio da lanchonete
# Leia um item e mostre o preço com get(). Se o item não existir, avise, sem usar in.

cardapio = {"pastel": 8.0, "suco": 6.5, "coxinha": 7.0}

# Escreva sua solução abaixo:
print("Itens disponíveis:")
for item, price in cardapio.items():
    print(f"- {item.title()}")
input_item = input("Digite o item desejado: ")
preco = cardapio.get(input_item.lower())
if preco is not None:
    print(f"Preço de {input_item}: R$ {preco:.2f}")
else:
    print(f"Item '{input_item}' não encontrado.")
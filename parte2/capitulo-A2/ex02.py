# A2.2 — Pedidos da lanchonete
# Pergunte um item e mostre quantas vezes ele foi pedido e a posição do primeiro pedido, contando a partir de 1. Se ninguém pediu o item, avise.

pedidos = ["pastel", "suco", "pastel", "coxinha", "suco", "pastel", "pão de queijo"]

print("Pedidos da lanchonete:")
for numero, item_lista in enumerate(sorted(set(pedidos)), start=1):
    print(f"{numero}. {item_lista}")

while True:
    item = input(
        "\nDigite o nome do item para consultar "
        "(ou 'sair' para encerrar): "
    ).strip().lower()

    if item == "sair":
        print("Saindo do programa.")
        break
    elif item in pedidos:
        quantidade = pedidos.count(item)
        primeira_posicao = pedidos.index(item) + 1
        print(
            f"O item '{item}' foi pedido {quantidade} vez(es). "
            f"Primeiro pedido na posição {primeira_posicao}."
        )
    else:
        print(f"Ninguém pediu '{item}'.")

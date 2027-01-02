# A1.4 — Cardápio alinhado
# Comece com as listas itens = ["Pão de queijo", "Suco", "Coxinha", "Bolo"] e precos = [4.5, 7, 6.25, 8].
# Mostre o cardápio alinhado, com os preços sempre com duas casas decimais, e o total de um pedido com um item de cada.

itens = ["Pão de queijo", "Suco", "Coxinha", "Bolo"]
precos = [4.5, 7, 6.25, 8]
quantidade = [1, 1, 1, 1]
# Escreva sua solução abaixo:
print("                 ==== CARDÁPIO ====")
for i in range(len(itens)):
    print(f"|{itens[i]:<15} ........................ R$ {precos[i]:>6.2f}|")

print("\n===================\n")
print("                   | PEDIDO REALIZADO |")
print("____________________________________________________________\n")
print("|   Itens                          | Quantidade |   Preço  |")
for i in range(len(itens)):
    print(f"|{itens[i]:<15} ..................|......{quantidade[i]}.....| R$ {precos[i]:>6.2f}|")
print(f"\nTotal: R$ {sum([precos[i] * quantidade[i] for i in range(len(itens))]):>6.2f}\n")
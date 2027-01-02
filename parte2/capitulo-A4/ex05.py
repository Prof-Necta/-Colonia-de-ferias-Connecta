# A4.5 — Reajuste de preços
# Monte o dicionário de preços com dict(zip()).
# Depois, com um único update(), mude o preço do café para 21.5 e acrescente o açúcar a 5.0. Mostre a tabela antes e depois.

produtos = ["arroz", "feijão", "café"]
precos = [25.0, 9.0, 18.0]

# Escreva sua solução abaixo:

tabela_precos = dict(zip(produtos, precos))
print("Tabela de preços antes do reajuste:")
for produto, preco in tabela_precos.items():
    print(f"{produto}: R$ {preco:.2f}")

tabela_precos.update({"café": 21.5, "açúcar": 5.0})
print("\nTabela de preços após o reajuste:")
for produto, preco in tabela_precos.items():
    print(f"{produto}: R$ {preco:.2f}")
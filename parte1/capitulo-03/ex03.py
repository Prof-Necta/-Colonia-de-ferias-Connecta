# 3.3 — Promoção de 10%
# Leia o preço de um produto e mostre o valor do desconto de 10% e o preço final.

# Escreva sua solução abaixo:
preco = float(input("Digite o preço do produto: "))
desconto = preco * 0.10
preco_final = preco - desconto
print("O valor do desconto é:", desconto)
print("O preço final é:", preco_final)
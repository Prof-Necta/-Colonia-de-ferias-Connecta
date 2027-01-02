# A7.2 — Preço final
# Crie a função calcular_preco(valor, desconto=0, frete=0), que devolve o preço final (o desconto é em %).
# Teste: calcular_preco(80), calcular_preco(80, 10), calcular_preco(80, frete=12.5) e calcular_preco(frete=5, valor=200, desconto=25).

# Escreva sua solução abaixo:
def calcular_preco(valor, desconto=0, frete=0):
    preco_final = valor - (valor * desconto / 100) + frete
    return preco_final

print(calcular_preco(80))
print(calcular_preco(80, 10))
print(calcular_preco(80, frete=12.5))
print(calcular_preco(frete=5, valor=200, desconto=25))
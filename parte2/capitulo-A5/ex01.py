# A5.1 — Sem repetidos
# Mostre quantas passagens houve, quantas pessoas diferentes passaram e quem foram, em ordem alfabética.

presencas = ["Ana", "Bia", "Ana", "Caio", "Bia", "Ana"]

# Escreva sua solução abaixo:
contagem_total = len(presencas)
pessoas_diferentes = set(presencas)
pessoas_ordenadas = sorted(pessoas_diferentes)

print(f"Total de passagens: {contagem_total}")
print(f"Total de pessoas diferentes: {len(pessoas_diferentes)}")
print("Pessoas diferentes (em ordem alfabética):")
for pessoa in pessoas_ordenadas:
    print(f"  {pessoa}")
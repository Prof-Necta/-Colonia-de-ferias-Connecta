# A2.1 — Ranking de notas
# Comece com notas = [7.5, 9.0, 6.0, 8.5, 10.0].
# Mostre as notas em ordem decrescente, a maior e a menor nota e, por fim, a lista original, que não pode ter sido alterada.

notas = [7.5, 9.0, 6.0, 8.5, 10.0]

# Escreva sua solução abaixo:
print("Notas em ordem decrescente:", sorted(notas, reverse=True))
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))
print("Lista original:", notas)
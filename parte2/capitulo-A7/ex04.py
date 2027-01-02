# A7.4 — Ranking de jogadores
# Mostre o ranking do maior para o menor número de pontos (com sorted(), key e lambda)
# e as palavras de ["programação", "git", "python", "lógica"] da mais curta para a mais longa.

jogadores = [("Duda", 12), ("Enzo", 30), ("Lara", 25), ("Mia", 30)]

# Escreva sua solução abaixo:
ranking_jogadores = sorted(jogadores, key=lambda x: x[1], reverse=True)
print("Ranking de jogadores (do maior para o menor número de pontos):")
for jogador in ranking_jogadores:
    print(f"{jogador[0]}: {jogador[1]} pontos")

palavras = ["programação", "git", "python", "lógica"]
palavras_ordenadas = sorted(palavras, key=len)
print("\nPalavras da mais curta para a mais longa:")
for palavra in palavras_ordenadas:
    print(f"{palavra}: {len(palavra)} caracteres")
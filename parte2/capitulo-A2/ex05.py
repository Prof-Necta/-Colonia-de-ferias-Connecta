# A2.5 — Placar do quiz
# Mostre o placar numerado com enumerate(). Depois, percorra as duas listas juntas com zip() para mostrar quem fez mais de 10 pontos.
# Por fim, mostre a média e o vencedor.

jogadores = ["Duda", "Enzo", "Lara"]
pontos = [12, 9, 15]

# Escreva sua solução abaixo:
print("Placar do quiz:")
sorted_scores = sorted(zip(pontos, jogadores), reverse=True)
for index, (score, player) in enumerate(sorted_scores, start=1):
    print(f"{index}. {player}: {score} pontos")

print("\nJogadores com mais de 10 pontos:")
for jogador, ponto in zip(jogadores, pontos):
    if ponto > 10:
        print(f"{jogador}: {ponto} ponto(s)")

print(f"\nMédia de pontos: {sum(pontos) / len(pontos):.2f}")

vencedor = max(zip(jogadores, pontos), key=lambda x: x[1])
print(f"Vencedor: {vencedor[0]} com {vencedor[1]} ponto(s)")
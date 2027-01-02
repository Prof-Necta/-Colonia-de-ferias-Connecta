# A6.1 — Poltronas do cinema
# Um cinema tem 3 fileiras com 5 poltronas cada (0 livre, 1 ocupada).
# Mostre a sala com L (livre) e X (ocupada) e quantas poltronas estão livres.

sala = [[0, 1, 1, 0, 0], [1, 1, 1, 1, 0], [0, 0, 1, 0, 0]]

# Escreva sua solução abaixo:
mapeamento = {0: "L", 1: "X"}
poltronas_livres = 0

for fileira in sala:
    for poltrona in fileira:
        print(mapeamento[poltrona], end=" ")
        if poltrona == 0:
            poltronas_livres += 1
    print()

print(f"Total de poltronas livres: {poltronas_livres}")
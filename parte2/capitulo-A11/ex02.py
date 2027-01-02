# A11.2 — Dados e sorteios
# Leia quantas vezes um dado de 6 faces deve ser lançado, guarde os resultados numa lista e mostre quantas vezes cada face saiu.
# No final, sorteie quem da lista ["Ana", "Bruno", "Carla", "Davi"] escolhe o filme hoje.

# Escreva sua solução abaixo:
import random

jogadas = int(input("Quantas vezes o dado vai ser lançado? "))
resultados = []

for _ in range(jogadas):
    resultados.append(random.randint(1,6))

for face in range(1, 7):
    print(f"Face {face}: {resultados.count(face)} vezes")

nomes = ["Ana", "Bruno", "Carla", "Davi"]
escolhido = random.choice(nomes)
print(f"Quem escolhe o filme hoje: {escolhido}")
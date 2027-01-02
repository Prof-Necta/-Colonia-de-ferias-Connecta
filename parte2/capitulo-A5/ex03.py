# A5.3 — Duas oficinas
# Mostre, em ordem alfabética: quem faz as duas oficinas, quem faz só robótica, quem faz só games e o total de alunos diferentes.

robotica = {"Ana", "Bia", "Caio", "Duda"}
games = {"Bia", "Duda", "Enzo"}

# Escreva sua solução abaixo:
ambas_oficinas = robotica & games
so_robótica = robotica - games
so_games = games - robotica
total_alunos = len(robotica | games)

print("Alunos que fazem ambas as oficinas (em ordem alfabética):")
for aluno in sorted(ambas_oficinas):
    print(f"  {aluno}")

print("Alunos que fazem só robótica (em ordem alfabética):")
for aluno in sorted(so_robótica):
    print(f"  {aluno}")

print("Alunos que fazem só games (em ordem alfabética):")
for aluno in sorted(so_games):
    print(f"  {aluno}")

print(f"Total de alunos diferentes: {total_alunos}")
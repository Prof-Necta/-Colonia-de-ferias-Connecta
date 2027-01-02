# A6.3 — Notas da turma
# Leia as notas de 3 alunos em 2 provas, guardando-as numa matriz (uma linha por aluno).
# Depois, mostre a média de cada aluno e a média de cada prova, com uma casa decimal.

# Escreva sua solução abaixo:
notas_provas_alunos = []
while len(notas_provas_alunos) < 3:
    aluno_notas = []
    while len(aluno_notas) < 2:
        nota = float(input(f"Digite a nota do aluno {len(notas_provas_alunos) + 1}, prova {len(aluno_notas) + 1}: "))
        aluno_notas.append(nota)
    notas_provas_alunos.append(aluno_notas)

# Calcular e mostrar a média de cada aluno
for i, aluno_notas in enumerate(notas_provas_alunos):
    media_aluno = sum(aluno_notas) / len(aluno_notas)
    print(f"Média do aluno {i + 1}: {media_aluno:.1f}")

# Calcular e mostrar a média de cada prova
for j in range(2):
    soma_prova = sum(notas_provas_alunos[i][j] for i in range(3))
    media_prova = soma_prova / 3
    print(f"Média da prova {j + 1}: {media_prova:.1f}")
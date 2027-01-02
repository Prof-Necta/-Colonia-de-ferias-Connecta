# 5.11 — Média da turma
# Pergunte quantos alunos tem a turma, leia a nota de cada um e mostre a média e quantos tiraram 7 ou mais.

# Escreva sua solução abaixo:
num_alunos = int(input("Digite o número de alunos na turma: "))
soma_notas = 0
alunos_aprovados = 0
for i in range(num_alunos):
    nota = float(input(f"Digite a nota do aluno {i + 1}: "))
    soma_notas += nota
    if nota >= 7:
        alunos_aprovados += 1

media = soma_notas / num_alunos if num_alunos > 0 else 0

print(f"A média da turma é: {media:.2f}")
print(f"O número de alunos aprovados é: {alunos_aprovados}")
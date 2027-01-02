# A3.4 — Melhor da turma
# Mostre cada aluno com a situação (aprovado com 7 ou mais), a média da turma com uma casa decimal e o aluno com a maior nota.

turma = [("Ana", 8.5), ("Bruno", 6.0), ("Carla", 9.5), ("Davi", 7.0)]

# Escreva sua solução abaixo:
for aluno, nota in turma:
    situacao = "aprovado" if nota >= 7 else "reprovado"
    print(f"{aluno}: {situacao}")

notas = [nota for _, nota in turma]
media = sum(notas) / len(notas)
print(f"Média da turma: {media:.1f}")

melhor_aluno = max(turma, key=lambda x: x[1])
print(f"Melhor aluno: {melhor_aluno[0]} com nota {melhor_aluno[1]}")
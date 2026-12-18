# 7.12 — Três vezes a mesma coisa
# Crie a função mostrar_situacao(nome, nota) e reescreva o programa com três chamadas. A saída tem de continuar igual.

nome = "Ana"
nota = 8
print("Aluno(a):", nome, "| Nota:", nota)
if nota >= 7:
    print("Situação: aprovado(a)")
else:
    print("Situação: em recuperação")

nome = "Bruno"
nota = 5.5
print("Aluno(a):", nome, "| Nota:", nota)
if nota >= 7:
    print("Situação: aprovado(a)")
else:
    print("Situação: em recuperação")

nome = "Carla"
nota = 7
print("Aluno(a):", nome, "| Nota:", nota)
if nota >= 7:
    print("Situação: aprovado(a)")
else:
    print("Situação: em recuperação")

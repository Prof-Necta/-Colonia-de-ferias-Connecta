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

# Solução abaixo:
def mostrar_situacao(nome, nota):
    print("Aluno(a):", nome, "| Nota:", nota)
    if nota >= 7:
        print("Situação: aprovado(a)")
    else:
        print("Situação: em recuperação")
lista_alunos = [("Ana", 8), ("Bruno", 5.5), ("Carla", 7)]
for aluno in lista_alunos:
    mostrar_situacao(aluno[0], aluno[1])
print("Fim do programa")
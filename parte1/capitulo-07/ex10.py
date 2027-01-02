# 7.10 — Situação do aluno
# Crie a função classificar_nota(nota), que devolve "aprovado" (7 ou mais), "recuperação" (de 5 até menos de 7) ou "reprovado" (menos de 5).
# Teste com cada nota da lista [9.5, 7, 6.9, 5, 3].

# Escreva sua solução abaixo:
def classificar_nota(nota):
    if nota >= 7:
        return "aprovado"
    elif nota >= 5:
        return "recuperação"
    else:
        return "reprovado"

# Teste a função com as notas da lista
notas = [9.5, 7, 6.9, 5, 3]
for nota in notas:
    print(f"Nota: {nota} - Situação: {classificar_nota(nota)}")
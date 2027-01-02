# 6.11 — Ficha do aluno
# Crie o dicionário aluno = {"nome": "Lara", "idade": 15, "curso": "Python"}.
# Mostre o nome, faça o aniversário dela (aumente a idade em 1), acrescente a chave "cidade" com um valor lido do teclado e mostre a ficha completa.

aluno = {"nome": "Lara", "idade": 15, "curso": "Python"}

# Escreva sua solução abaixo:
print(f"Nome: {aluno['nome']}")
aluno['idade'] = 1 + aluno['idade']
cidade = input("Digite a cidade: ")
aluno['cidade'] = cidade
print("Ficha completa:")
for chave, valor in aluno.items():
    print(f"{chave.capitalize()}: {valor}")
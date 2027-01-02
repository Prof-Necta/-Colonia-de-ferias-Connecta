# 4.10 — Tela de login
# O sistema tem o usuário aluno e a senha connecta123.
# Leia o usuário e a senha e libere o acesso só se os dois estiverem corretos.

# Escreva sua solução abaixo:
list_username = ["aluno", "professor"]
list_password = ["connecta123", "prof123"]

username = input("Digite o usuário: ")
password = input("Digite a senha: ")

if (username, password) in zip(list_username, list_password):
    print("Acesso liberado.")
else:
    print("Usuário ou senha incorretos.")
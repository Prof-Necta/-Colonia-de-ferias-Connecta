# 7.1 — Saudação
# Crie a função saudacao(nome), que mostra uma mensagem de boas-vindas. Depois, leia dois nomes e chame a função para cada um.

# Escreva sua solução abaixo:
def saudacao(nome):
    print(f"Bem-vindo(a), {nome}!")

nome1 = input("Digite o primeiro nome: ").title()
nome2 = input("Digite o segundo nome: ").title()

saudacao(nome1)
saudacao(nome2)
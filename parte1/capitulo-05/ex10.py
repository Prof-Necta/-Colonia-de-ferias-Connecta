# 5.10 — É primo?
# Um número é primo quando tem exatamente dois divisores: 1 e ele mesmo.
# Leia um número inteiro maior que 1, conte quantos divisores ele tem (com for e %) e diga se é primo.

# Escreva sua solução abaixo:
num = int(input("Digite um número inteiro maior que 1: "))
while num <= 1:
    print("Número inválido. Digite um número maior que 1.")
    num = int(input("Digite um número inteiro maior que 1: "))
else:
    divisores = 0
    for i in range(1, num + 1):
        if num % i == 0:
            divisores = 1 + divisores
    if divisores == 2:
        print(f"{num} é um número primo.")
    else:
        print(f"{num} não é um número primo.")
        print(f"Ele possui {divisores} divisores.")
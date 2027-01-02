# 5.14 — Adivinhe o número
# O número secreto é 42. Leia palpites até a pessoa acertar, dizendo a cada vez se o número secreto é maior ou menor.
# No final, mostre em quantas tentativas ela acertou.

# Escreva sua solução abaixo:
num_secreto = 42
tentativas = 0
while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas = 1 + tentativas
    
    if palpite < num_secreto:
        print("O número secreto é maior.")
    elif palpite > num_secreto:
        print("O número secreto é menor.")
    else:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break

# Versão com número secreto aleatório:
import random
num_secreto_aleatorio = random.randint(1, 1000)
tentativas = 0
while True:
    palpite = int(input("Digite seu palpite (entre 1 e 1000): "))
    tentativas = 1 + tentativas
    
    if palpite < num_secreto_aleatorio:
        print("O número secreto é maior.")
    elif palpite > num_secreto_aleatorio:
        print("O número secreto é menor.")
    else:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break
# A11.3 — Adivinhe o número (agora de verdade)
# Refaça o exercício 5.14, mas agora o número secreto é sorteado de 1 a 100 a cada partida.

# Escreva sua solução abaixo:
import random
num_secreto = random.randint(1,100)
tentativas = 0
tentativas2 = 0

def busca_binaria(lista, alvo):
    comparacoes = 0
    esquerda, direita = 0, len(lista) - 1
    while esquerda <= direita:
        comparacoes += 1
        meio = (esquerda + direita) // 2
        if lista[meio] == alvo:
            return (meio, comparacoes)
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return (-1, comparacoes)

numeros = list(range(1, 101))  # Lista de 1 a 100

posicao, tentativas = busca_binaria(numeros, num_secreto)
print(f"Número secreto: {num_secreto}")
print(f"A busca binária acertou em {tentativas} tentativas (O número é {posicao+1}).")


while True:
    palpite = int(input("Digite seu palpite entre 1 e 100: "))
    tentativas2 = 1 + tentativas2
    
    if palpite < num_secreto:
        print("O número secreto é maior.")
    elif palpite > num_secreto:
        print("O número secreto é menor.")
    else:
        print(f"Parabéns! Você acertou em {tentativas2} tentativas.")
        break



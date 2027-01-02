# A6.4 — Jogo da velha
# Faça um jogo da velha para duas pessoas, com o tabuleiro numa matriz 3x3.
# Os jogadores se alternam (X começa) informando a linha e a coluna, de 1 a 3.
# Recuse posições ocupadas ou fora do tabuleiro. O jogo termina com vitória ou empate.

# Escreva sua solução abaixo:
def criar_tabuleiro():
    return [[" " for _ in range(3)] for _ in range(3)]


def mostrar_tabuleiro(jogo):
    print("\nTabuleiro:")
    for i, linha in enumerate(jogo):
        print(" | ".join(linha))
        if i < 2:
            print("-" * 9)


def verificar_vitoria(jogo, jogador):
    for i in range(3):
        if all(jogo[i][j] == jogador for j in range(3)):
            return True
        if all(jogo[j][i] == jogador for j in range(3)):
            return True
    if all(jogo[i][i] == jogador for i in range(3)):
        return True
    if all(jogo[i][2 - i] == jogador for i in range(3)):
        return True
    return False


def verificar_empate(jogo):
    return all(celula != " " for linha in jogo for celula in linha)


def main():
    jogo = criar_tabuleiro()
    jogador_atual = "X"

    while True:
        mostrar_tabuleiro(jogo)
        try:
            linha = int(input(f"Jogador {jogador_atual}, digite a linha (1-3): ")) - 1
            coluna = int(input(f"Jogador {jogador_atual}, digite a coluna (1-3): ")) - 1
        except ValueError:
            print("Entrada inválida. Digite números de 1 a 3.")
            continue

        if linha not in range(3) or coluna not in range(3):
            print("Posição fora do tabuleiro. Tente novamente.")
            continue
        if jogo[linha][coluna] != " ":
            print("Posição ocupada. Tente novamente.")
            continue

        jogo[linha][coluna] = jogador_atual

        if verificar_vitoria(jogo, jogador_atual):
            mostrar_tabuleiro(jogo)
            print(f"Jogador {jogador_atual} venceu!")
            break

        if verificar_empate(jogo):
            mostrar_tabuleiro(jogo)
            print("Empate!")
            break

        jogador_atual = "O" if jogador_atual == "X" else "X"
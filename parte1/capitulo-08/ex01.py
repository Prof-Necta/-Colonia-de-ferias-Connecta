# 8.1 — Jogo da forca
# Requisitos:
# - A palavra secreta é ferias e a pessoa tem 6 vidas.
# - A cada rodada, mostre a palavra com _ nas letras ainda não descobertas e as vidas que restam.
# - Aceite só uma letra por vez (sem diferenciar maiúsculas) e avise se a letra já foi tentada, sem tirar vida.
# - Cada letra errada tira uma vida. O jogo acaba quando a pessoa descobre a palavra ou fica sem vidas.
# - Use pelo menos duas funções: uma que monta a palavra para exibição e outra que diz se a pessoa venceu.

# Escreva sua solução abaixo:

palavra_secreta = "ferias"
vidas = 6
letras_tentadas = []



def montar_palavra():
    palavra_exibicao = ""
    for letra in palavra_secreta:
        if letra in letras_tentadas:
            palavra_exibicao += letra
        else:
            palavra_exibicao += "_"
    return palavra_exibicao


def verificar_vitoria():
    return "_" not in montar_palavra()


rodada = 1
while vidas > 0:
    print(f"Rodada {rodada}:")
    print(f"Palavra: {montar_palavra()}")
    print(f"Vidas restantes: {vidas}")
    letra = input("Digite uma letra: ").strip().lower()

    while len(letra) != 1 or not letra.isalpha():
        print("Digite apenas uma letra por vez.")
        letra = input("Digite uma letra: ").strip().lower()

    if letra in letras_tentadas:
        print("Você já tentou essa letra. Tente outra.")
    else:
        letras_tentadas.append(letra)
        if letra in palavra_secreta:
            print("Acertou!")
        else:
            vidas -= 1
            print("Errou!")
            if vidas == 0:
                print(f"Você perdeu! A palavra era '{palavra_secreta}'.")
                break

    if verificar_vitoria():
        print(f"Parabéns! Você venceu! A palavra era '{palavra_secreta}'.")
        break

    rodada += 1

# 7.8 — Contador de vogais
# Crie a função contar_vogais(palavra), que devolve quantas vogais a palavra tem (com ou sem letras maiúsculas).
# Leia palavras até a pessoa digitar fim.

# Escreva sua solução abaixo:
def contar_vogais(palavra):
    vogais = 'aeiouAEIOU'
    contador = 0
    for letra in palavra:
        if letra in vogais:
            contador += 1
    return contador

while True:
    palavra = input("Digite uma palavra (ou 'pronto' para encerrar): ")
    if palavra.lower() == 'pronto':
        break
    print(f"A palavra '{palavra}' tem {contar_vogais(palavra)} vogais.")
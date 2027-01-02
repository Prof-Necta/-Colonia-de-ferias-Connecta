# 6.8 — Vogais e consoantes
# Leia uma palavra (só letras, sem acento) e conte as vogais e as consoantes.
# Converta a palavra para minúsculas com lower(), percorra as letras com for e use in "aeiou".

# Escreva sua solução abaixo:
palavra = input("Digite uma palavra (só letras, sem acento): ").lower()
vogais = 0
consoantes = 0
palavra = palavra.lower()
for letra in palavra:
    if letra in "aeiou":
        vogais = 1 + vogais
    elif letra.isalpha():
        consoantes = 1 + consoantes

print(f"Vogais: {vogais}")
print(f"Consoantes: {consoantes}")
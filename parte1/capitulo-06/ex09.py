# 6.9 — De trás para frente
# Leia uma palavra e monte, com um for, a palavra ao contrário. Depois, diga se ela é um palíndromo.

# Escreva sua solução abaixo:
palavra = input("Digite uma palavra: ").lower()
palavra_invertida = ""
for letra in palavra:
    palavra_invertida = letra + palavra_invertida
print(f"A palavra invertida é: {palavra_invertida}".title())
if palavra == palavra_invertida:
    print("A palavra é um palíndromo.")
else:
    print("A palavra não é um palíndromo.")
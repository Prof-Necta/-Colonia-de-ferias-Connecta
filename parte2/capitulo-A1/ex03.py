# A1.3 — Palíndromo de verdade
# Refaça o exercício 6.9 com fatiamento: diga se uma frase é um palíndromo, ignorando os espaços e as diferenças entre maiúsculas e minúsculas.

# Escreva sua solução abaixo:
import unicodedata

print("Digite uma frase:")
frase = input().lower()

frase = "".join(
    caractere
    for caractere in unicodedata.normalize("NFD", frase)
    if unicodedata.category(caractere) != "Mn" and not caractere.isspace()
)

if frase == frase[::-1]:
    print("A frase é um palíndromo.")
else:
    print("A frase não é um palíndromo.")
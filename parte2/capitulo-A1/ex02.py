# A1.2 — Raio-X da frase
# Leia uma frase e mostre quantas palavras ela tem, a primeira e a última palavra e a frase com as palavras unidas por _.

# Escreva sua solução abaixo:
print("Digite uma frase:")
frase = input().strip()
palavras = frase.split()
print(f"Quantidade de palavras: {len(palavras)}")
print(f"Primeira palavra: {palavras[0]}")
print(f"Última palavra: {palavras[-1]}")
print(f"Frase com palavras unidas por _: {'_'.join(palavras)}")
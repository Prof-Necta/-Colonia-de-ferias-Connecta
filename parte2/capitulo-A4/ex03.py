# A4.3 — Letra por letra
# Leia uma palavra e conte quantas vezes cada letra aparece, guardando a contagem num dicionário.

# Escreva sua solução abaixo:
print("Digite uma palavra:")
palavra = input().lower()
contagem = {}
for letra in palavra:
    contagem[letra] = contagem.get(letra, 0) + 1
for letra, quantidade in contagem.items():
    print(f"{letra}: {quantidade}")
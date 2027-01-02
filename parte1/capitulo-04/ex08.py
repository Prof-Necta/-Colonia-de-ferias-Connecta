# 4.8 — Ano bissexto
# Um ano é bissexto quando é divisível por 4 e não é divisível por 100, ou quando é divisível por 400.
# Leia um ano e diga se ele é bissexto.

# Escreva sua solução abaixo:
ano = int(input("Digite um ano: "))
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"O ano {ano} é bissexto.")
else:
    print(f"O ano {ano} não é bissexto.")
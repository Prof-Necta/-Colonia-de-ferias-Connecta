# 7.6 — O maior de todos
# Crie a função maior(a, b), que devolve o maior de dois números.
# Depois, crie maior_de_tres(a, b, c), que usa a função maior (sem repetir comparações) para devolver o maior de três números.

# Escreva sua solução abaixo:
def maior(a, b):
    if a > b:
        return a
    else:
        return b

def maior_de_tres(a, b, c):
    return maior(maior(a, b), c)

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
c = int(input("Digite o terceiro número: "))
print("O maior número é:", maior_de_tres(a, b, c))
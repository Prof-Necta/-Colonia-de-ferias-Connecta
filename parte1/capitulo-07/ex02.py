# 7.2 — O dobro
# Crie a função dobro(numero), que devolve (com return) o dobro do número.
# Leia um número e mostre o dobro e o dobro do dobro, chamando a função duas vezes.

# Escreva sua solução abaixo:
def dobro(numero):
    return numero * 2

num = int(input("Digite um número: "))
print(f"O dobro de {num} é {dobro(num)}")
print(f"O dobro do dobro de {num} é {dobro(dobro(num))}")
# 7.5 — É par?
# Crie a função eh_par(numero), que devolve True se o número for par e False se for ímpar. Teste com os números de 1 a 5.

# Escreva sua solução abaixo:
def eh_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

numero = int(input("Digite um número: "))
if eh_par(numero):
    print(f"O número {numero} é par.")
else:
    print(f"O número {numero} é ímpar.")
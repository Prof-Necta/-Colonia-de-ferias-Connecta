# 7.9 — Caçador de primos
# Crie a função eh_primo(numero), que devolve True se o número for primo.
# Depois, use a função para montar uma lista com todos os primos de 1 a 30.

# Escreva sua solução abaixo:
def eh_primo(numero):
    if numero < 2:
        return False
    else:
        numero_divisores = 0
        for i in range(1, numero + 1):
            if numero % i == 0:
                numero_divisores = numero_divisores + 1
                if numero_divisores > 2:
                    break
        if numero_divisores == 2:
            return True
        else:
            return False


print ("Números primos de 1 a 30:")
for i in range(1, 31):
    if eh_primo(i):
        print(i)
# A8.1 — Contagem regressiva recursiva
# Crie a função recursiva contagem(n), que mostra os números de n até 1 e, no caso base (n igual a 0), mostra Feliz Ano-Novo!. Não use laços.

# Escreva sua solução abaixo:
def contagem(n):
    if n == 0:
        print("Feliz Ano-Novo!")
    else:
        print(n)
        contagem(n - 1)

contagem(5)  # Exemplo de chamada da função
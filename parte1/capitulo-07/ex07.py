# 7.7 — Média de uma lista
# Crie a função media_lista(numeros), que recebe uma lista de números e devolve a média. Se a lista estiver vazia, devolva 0.

# Escreva sua solução abaixo:
def media_lista(numeros):
    if len(numeros) == 0:
        return 0
    else:
        return sum(numeros) / len(numeros)
    
numeros = []
while True:
    entrada = input("Digite um número (ou 'Pronto' para encerrar): ")
    if entrada.lower() == 'pronto':
        break
    try:
        numero = float(entrada)
        numeros.append(numero)  
    except ValueError:
        print("Por favor, digite um número válido.")    

print("A média dos números digitados é:", media_lista(numeros))
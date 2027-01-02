# A8.4 — Inverter e conferir
# Crie a função recursiva inverter(texto), que devolve o texto de trás para frente, sem usar [::-1] nem laços.
# Depois, use-a numa função eh_palindromo(texto).

# Escreva sua solução abaixo:
def inverter(texto):
    if len(texto) == 0:
        return ""
    else:
        return texto[-1] + inverter(texto[:-1])

def eh_palindromo(texto):
    # Remove espaços e converte para minúsculas
    texto = texto.replace(" ", "").lower()
    # Inverte o texto
    texto_invertido = inverter(texto)
    # Compara o texto original com o invertido
    return texto == texto_invertido

palavra = input("Digite uma palavra ou frase para verificar se é um palíndromo: ")
if eh_palindromo(palavra):
    print(f'"{palavra}" é um palíndromo.')
else:
    print(f'"{palavra}" não é um palíndromo.')
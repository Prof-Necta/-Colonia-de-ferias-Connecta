# A7.3 — Estatísticas de uma vez
# Crie a função estatisticas(*numeros), com docstring, que devolve uma tupla com a soma, a média, o menor e o maior número.
# Se nenhum número for passado, devolva (0, 0, 0, 0).

# Escreva sua solução abaixo:
def estatisticas(*numeros):
    """
    Calcula estatísticas de uma lista de números.

    Args:
        *numeros: Uma quantidade variável de números.

    Returns:
        tuple: Uma tupla contendo a soma, a média, o menor e o maior número.
               Se nenhum número for passado, retorna (0, 0, 0, 0).
    """
    if not numeros:
        return (0, 0, 0, 0)
    
    soma = sum(numeros)
    media = soma / len(numeros)
    menor = min(numeros)
    maior = max(numeros)
    
    return (soma, media, menor, maior)

numeros = [float(x) for x in input("Digite os números separados por ponto-e-vírgula: ").split(';')]
print(f"Soma: {estatisticas(*numeros)[0]}, Média: {estatisticas(*numeros)[1]}, Menor: {estatisticas(*numeros)[2]}, Maior: {estatisticas(*numeros)[3]}")
# A6.2 — Somas da tabela
# Mostre a soma de cada linha, a soma de cada coluna e a soma da diagonal principal.

m = [[3, 8, 1], [6, 2, 7], [5, 4, 9]]

# Escreva sua solução abaixo:
soma = 0
for i in range(len(m)):
    soma_linha = sum(m[i])
    print(f"Soma da linha {i + 1}: {soma_linha}")
    soma += soma_linha

# Calcular a soma de cada coluna
for j in range(len(m[0])):
    soma_coluna = sum(m[i][j] for i in range(len(m)))
    print(f"Soma da coluna {j + 1}: {soma_coluna}")

# Calcular a soma da diagonal principal
soma_diagonal = sum(m[i][i] for i in range(len(m)))
print(f"Soma da diagonal principal: {soma_diagonal}")

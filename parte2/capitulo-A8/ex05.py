# A8.5 — Fibonacci, rápido e devagar
# Crie a função recursiva fibonacci(n) (com fibonacci(0) = 0 e fibonacci(1) = 1) e mostre os 10 primeiros números.
# Depois, conte quantas vezes a função foi chamada para calcular fibonacci(20), usando um contador numa lista.

# Escreva sua solução abaixo:
def fibonacci(n, contador):
    contador[0] += 1
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1, contador) + fibonacci(n - 2, contador)

fibonacci_10 = [fibonacci(i, [0]) for i in range(10)]
print("Os 10 primeiros números da sequência de Fibonacci são:", fibonacci_10)

contador = [0]
resultado = fibonacci(20, contador)
print(f"fibonacci(20) = {resultado}")
print(f"O número de chamadas da função para calcular fibonacci(20) é: {contador[0]}")

# Outra versão mais eficiente
def fibonacci_rapido(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

contador2 = [0]
print(f"fibonacci_rapido(20) = {fibonacci_rapido(20)}")
print(f"O número de chamadas da função para calcular fibonacci_rapido(20) é: {contador2[0]} (não há chamadas recursivas nesta versão)")

# Outra versão usando memorização
def fibonacci_memorizado(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    elif n == 1:
        return 1
    memo[n] = fibonacci_memorizado(n - 1, memo) + fibonacci_memorizado(n - 2, memo)
    return memo[n]

contador3 = [0]
resultado_memorizado = fibonacci_memorizado(20)
print(f"fibonacci_memorizado(20) = {resultado_memorizado}")
print(f"O número de chamadas da função para calcular fibonacci_memorizado(20) é: {contador3[0]} (não há chamadas recursivas nesta versão devido à memorização)")
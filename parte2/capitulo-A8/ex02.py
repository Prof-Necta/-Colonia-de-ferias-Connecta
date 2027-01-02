# A8.2 — Soma e potência
# Crie duas funções recursivas: soma_ate(n), que devolve 1 + 2 + ... + n, e potencia(base, expoente),
# que devolve base elevado a expoente (com expoente inteiro, 0 ou maior). Não use laços nem **.

# Escreva sua solução abaixo:
def soma_ate(n):
    if n <= 0:
        return 0
    return n + soma_ate(n - 1)

def potencia(base, expoente):
    if expoente == 0:
        return 1
    return base * potencia(base, expoente - 1)

input1 = int(input("Digite um número inteiro positivo para calcular a soma até ele: "))
input2_base = int(input("Digite a base para calcular a potência: "))
input2_exp = int(input("Digite o expoente (0 ou maior) para calcular a potência: "))

print(f"Soma até {input1}: {soma_ate(input1)}")

if input2_exp < 0:
    print("O expoente precisa ser 0 ou maior.")
else:
    print(f"{input2_base} elevado a {input2_exp}: {potencia(input2_base, input2_exp)}")
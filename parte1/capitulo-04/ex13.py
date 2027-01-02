# 4.13 — Calculadora de quatro operações
# Leia dois números e uma operação (+, -, * ou /) e mostre a conta com o resultado.
# Avisar "Não é possível dividir por zero." se a operação for / e o segundo número for 0.
# Avisar "Operação inválida." se a operação não for uma das quatro.

# Escreva sua solução abaixo:
input_num1 = float(input("Digite o primeiro número: "))
input_num2 = float(input("Digite o segundo número: "))
operation = input("Digite a operação (+, -, * ou /): ").strip()

if operation == '+':
    result = input_num1 + input_num2
    print(f"{input_num1} + {input_num2} = {result}")
elif operation == '-':
    result = input_num1 - input_num2
    print(f"{input_num1} - {input_num2} = {result}")
elif operation == '*':
    result = input_num1 * input_num2
    print(f"{input_num1} * {input_num2} = {result}")
elif operation == '/':
    if input_num2 == 0:
        print("Não é possível dividir por zero.")
    else:
        result = input_num1 / input_num2
        print(f"{input_num1} / {input_num2} = {result}")
else:
    print("Operação inválida.")
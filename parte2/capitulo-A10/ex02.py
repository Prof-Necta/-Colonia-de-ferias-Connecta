# A10.2 — Calculadora sem sustos
# Leia dois números e mostre a divisão. Trate separadamente o número inválido e a divisão por zero,
# use else para mostrar o resultado com duas casas decimais e finally para agradecer.

# Escreva sua solução abaixo:
def teste_numero(numero):
    while True:
        try:
            numero = int(input(numero))
            return numero
        except ValueError:
            print("Valor inválido. Por favor, digite um número inteiro.")


try:
    num1 = teste_numero("Digite o primeiro número:")
    num2 = teste_numero("Digite o segundo número:")

    try:
        resultado = num1 / num2
    except ZeroDivisionError:
        print("Não é possível dividir por zero.")
    else:
        print(f"Resultado: {resultado:.2f}")
finally:
    print("Obrigado por usar a calculadora!")


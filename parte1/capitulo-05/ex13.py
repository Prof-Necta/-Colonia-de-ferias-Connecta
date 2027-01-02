# 5.13 — Menu da calculadora
# Faça um menu que se repete com while True até a pessoa escolher 0.
# A opção 1 soma dois números inteiros; a 2 mostra a tabuada de 1 a 5 de um número.
# Qualquer outra opção mostra Opção inválida.

# Escreva sua solução abaixo:
while True:
    print("Menu da calculadora:")
    print("1 - Somar dois números inteiros")
    print("2 - Mostrar a tabuada de 1 a 5 de um número")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        num1 = int(input("Digite o primeiro número inteiro: "))
        num2 = int(input("Digite o segundo número inteiro: "))
        soma = num1 + num2
        print(f"A soma de {num1} e {num2} é {soma}.")
        
    elif opcao == "2":
        numero = int(input("Digite um número para ver a tabuada de 1 a 5: "))
        for i in range(1, 6):
            print(f"{numero} x {i} = {numero * i}")
            
    elif opcao == "0":
        print("Saindo do programa.")
        break
        
    else:
        print("Opção inválida. Tente novamente.")
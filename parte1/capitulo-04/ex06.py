# 4.6 — Calculadora de IMC
# imc = peso / (altura * altura). Leia o peso (kg) e a altura (m), mostre o IMC e a classificação:
# menor que 18.5: abaixo do peso
# de 18.5 até menos de 25: peso normal
# de 25 até menos de 30: sobrepeso
# 30 ou mais: obesidade

# Escreva sua solução abaixo:
peso = float(input("Digite o seu peso em kg: "))
altura = float(input("Digite a sua altura em metros: "))
imc = peso / (altura * altura)
if imc < 18.5:
    print(f"Seu IMC é {imc:.2f}. Classificação: abaixo do peso.")
elif imc < 25:
    print(f"Seu IMC é {imc:.2f}. Classificação: peso normal.")
elif imc < 30:
    print(f"Seu IMC é {imc:.2f}. Classificação: sobrepeso.")
else:
    print(f"Seu IMC é {imc:.2f}. Classificação: obesidade.")
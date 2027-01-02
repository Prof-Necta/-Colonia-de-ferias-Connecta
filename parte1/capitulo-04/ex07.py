# 4.7 — Faixa etária
# Leia a idade de uma pessoa e mostre a faixa etária:
# criança (até 12 anos), adolescente (13 a 17), adulto (18 a 59) ou idoso (60 ou mais).

# Escreva sua solução abaixo:
idade = int(input("Digite a idade da pessoa: "))
if idade <= 12:
    print("Faixa etária: criança")
elif idade <= 17:
    print("Faixa etária: adolescente")
elif idade <= 59:
    print("Faixa etária: adulto")
else:
    print("Faixa etária: idoso")
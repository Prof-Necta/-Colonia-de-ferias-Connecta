# 6.10 — Dias da semana
# Guarde os dias da semana numa tupla, de domingo a sábado.
# Leia um número de 1 a 7 e mostre o dia correspondente. Avise se o número não estiver entre 1 e 7.

# Escreva sua solução abaixo:
dias_da_semana = ("domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado")
numero = int(input("Digite um número de 1 a 7: "))
if 1 <= numero <= 7:
    print(f"O dia correspondente ao número {numero} é: {dias_da_semana[numero - 1].title()}.")
else:
    print("Número inválido. Por favor, digite um número entre 1 e 7.")
# 4.11 — Nível da bateria
# Leia o nível da bateria do celular (de 0 a 100) e mostre:
# Valor inválido. se o número for menor que 0 ou maior que 100;
# Bateria fraca: conecte o carregador. se for até 20;
# Bateria ok. se for de 21 até 79;
# Bateria carregada! se for 80 ou mais.

# Escreva sua solução abaixo:
bateria = int(input("Digite o nível da bateria (0 a 100): "))
if bateria < 0 or bateria > 100:
    print("Valor inválido.")
elif bateria <= 20:
    print("Bateria fraca: conecte o carregador.")
elif bateria <= 79:
    print("Bateria ok.")
else:
    print("Bateria carregada!")
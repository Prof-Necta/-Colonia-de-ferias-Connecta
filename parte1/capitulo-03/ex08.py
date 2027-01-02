# 3.8 — Segundos em horas, minutos e segundos
# Leia uma quantidade de segundos e mostre quantas horas, minutos e segundos ela tem.

# Escreva sua solução abaixo:
tempo_em_segundos = int(input("Digite a quantidade de segundos: "))
horas = tempo_em_segundos // 3600
minutos = (tempo_em_segundos % 3600) // 60
segundos = tempo_em_segundos % 60
print(f"{tempo_em_segundos} segundos equivalem a {horas} horas, {minutos} minutos e {segundos} segundos.")
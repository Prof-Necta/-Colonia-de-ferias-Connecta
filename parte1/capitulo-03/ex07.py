# 3.7 — Balas para todos
# Leia quantas balas há no pacote e quantos amigos vão dividi-las.
# Cada amigo recebe a mesma quantidade, e o que sobrar fica com você. Use // e %.

# Escreva sua solução abaixo:
balas = int(input("Digite a quantidade de balas no pacote: "))
amigos = int(input("Digite a quantidade de amigos: "))
balas_por_amigo = balas // amigos
balas_sobrando = balas % amigos
print("Cada amigo recebe:", balas_por_amigo, "balas")
print("Balas sobrando para você:", balas_sobrando)
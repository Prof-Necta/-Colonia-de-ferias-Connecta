# A1.1 — Iniciais
# Leia um nome completo e mostre o nome com as iniciais maiúsculas e as iniciais com ponto. Use split() para separar os nomes.

# Escreva sua solução abaixo:
print("Digite seu nome completo:")
nome_completo = input().strip()
print("Nome completo:", nome_completo.title())
iniciais = [parte[0].upper() for parte in nome_completo.split() if len(parte) > 3]
print("Iniciais com ponto:", ".".join(iniciais) + ".")

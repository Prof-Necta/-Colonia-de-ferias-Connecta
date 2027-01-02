# A3.2 — Troca de lugares
# Leia dois nomes e troque o conteúdo das duas variáveis sem usar uma terceira variável.

# Escreva sua solução abaixo:
nome1 = input("Digite o primeiro nome: ")
nome2 = input("Digite o segundo nome: ")

# Troca de lugares
nome1, nome2 = nome2, nome1

print(f"Após a troca: {nome1} e {nome2}")
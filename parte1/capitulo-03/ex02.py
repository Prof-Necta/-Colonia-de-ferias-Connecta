# 3.2 — Média de três notas
# Leia três notas (podem ter casas decimais) e mostre a média.

# Escreva sua solução abaixo:
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
lista_notas = [nota1, nota2, nota3]
media = sum(lista_notas) / len(lista_notas)
print("A média das três notas é:", media)
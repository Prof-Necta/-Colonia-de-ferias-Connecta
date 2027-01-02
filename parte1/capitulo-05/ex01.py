# 5.1 — Contagem para o Ano-Novo
# Leia um número e faça a contagem regressiva até 0 com while. No final, deseje feliz Ano-Novo.

# Escreva sua solução abaixo:
num = int(input("Digite um número para iniciar a contagem regressiva: "))
while num >= 0:
    print(num)
    num = num - 1
print("Feliz Ano-Novo!")
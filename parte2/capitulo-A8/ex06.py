# A8.6 — Torre de Hanói
# Crie a função hanoi(n, origem, destino, auxiliar) e mostre os movimentos para 3 discos.

# Escreva sua solução abaixo:
def hanoi(n, origem, destino, auxiliar):
    if n == 1:
        print(f"Mova o disco 1 de {origem} para {destino}")
        return
    hanoi(n - 1, origem, auxiliar, destino)
    print(f"Mova o disco {n} de {origem} para {destino}")
    hanoi(n - 1, auxiliar, destino, origem)

discos = int(input("Digite o número de discos para a Torre de Hanói: "))
print(f"Movimentos para resolver a Torre de Hanói com {discos} discos:")
hanoi(discos, 'A', 'C', 'B')
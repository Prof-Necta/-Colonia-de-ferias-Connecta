# 3.11 — Quanto custa a viagem?
# Leia a distância da viagem (km), os litros de combustível que o carro gastou e o preço do litro.
# Mostre o consumo (quilômetros por litro) e o custo total.

# Escreva sua solução abaixo:
distancia = float(input("Digite a distância da viagem (km): "))
litros = float(input("Digite a quantidade de litros de combustível gasto: "))
preco_litro = float(input("Digite o preço do litro de combustível: "))
consumo = distancia / litros
custo_total = litros * preco_litro
print(f"Consumo: {consumo:.2f} km/l")
print(f"Custo total da viagem: R${custo_total:.2f}")
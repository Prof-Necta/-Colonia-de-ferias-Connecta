# 3.9 — A conta do restaurante
# Leia o valor da conta e o número de pessoas. Acrescente 10% de serviço e mostre quanto cada pessoa paga.

# Escreva sua solução abaixo:
conta = float(input("Digite o valor da conta: "))
pessoas = int(input("Digite o número de pessoas: "))
servico = conta * 0.10
total = conta + servico
por_pessoa = total / pessoas
print(f"Cada pessoa deve pagar: {por_pessoa:.2f}")
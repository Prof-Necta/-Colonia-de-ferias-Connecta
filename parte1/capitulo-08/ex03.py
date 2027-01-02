# 8.3 — Controle de gastos do mês
# Requisitos:
# - Leia o orçamento do mês e, depois, os gastos (descrição e valor em reais inteiros) até a pessoa digitar fim.
# - Os valores devem ser validados: só algarismos. Guarde os gastos numa lista de dicionários.
# - No final, mostre a quantidade de gastos, o total, a média, o maior gasto e se o orçamento foi respeitado.
# - Calcule o total e o maior gasto com funções que recebem a lista.

# Escreva sua solução abaixo:

orçamento = input("Digite o orçamento do mês (em reais): ").strip()
while not orçamento.isdigit():
    print("Valor inválido. Digite apenas números inteiros.")
    orçamento = input("Digite o orçamento do mês (em reais): ").strip()

saidas = []

def calcular_total(saidas):
    return sum(gasto["valor"] for gasto in saidas)

input("Aperte enter para começar a registrar os gastos:\n")
while True:
    descricao = input("Descrição do gasto (ou 'fim' para encerrar): ").strip()
    if descricao.lower() == "fim":
        break
    valor = input("Valor do gasto (em reais): ").strip()
    while not valor.isdigit():
        print("Valor inválido. Digite apenas números inteiros.")
        valor = input("Valor do gasto (em reais): ").strip()
    saidas.append({"descricao": descricao, "valor": int(valor)})

print("=== CONTROLE DE GASTOS ===\n")
print(f"Orçamento do mês: R$ {orçamento}")
for gasto in saidas:
    print(f"- {gasto['descricao']}: R$ {gasto['valor']}")
print(f"\nGastos registrados: {len(saidas)}")
print(f"Total: R$ {calcular_total(saidas)}")
print(f"Média por gasto: R$ {calcular_total(saidas)/len(saidas) if saidas else 0:.2f}")
print(f"Maior gasto: R$ {max(gasto['valor'] for gasto in saidas) if saidas else 0}")
if calcular_total(saidas) > int(orçamento):
    print(f"Atenção: você passou do orçamento em R$ {calcular_total(saidas) - int(orçamento)}")
else:
    print(f"Dentro do orçamento! Sobram R$ {int(orçamento) - calcular_total(saidas)}")
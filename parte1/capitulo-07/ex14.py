# 7.14 — Caixa eletrônico
# Faça um caixa eletrônico com saldo inicial de R$ 100.
# Crie funções para depositar e sacar que atualizam o histórico e devolvem o novo saldo.
# O saque só acontece se houver saldo suficiente. O menu se repete até a opção 0.

# Escreva sua solução abaixo:
saldo = 100.0
saldoemreais = f"R$ {saldo:.2f}"
transacoes = []


def mostrar_menu():
    print("1. Depositar")
    print("2. Sacar")
    print("3. Consultar extrato")
    print("0. Sair")


def depositar(saldo, transacoes):
    valor = float(input("Digite o valor a depositar: "))
    if valor > 0:
        saldo += valor
        transacoes.append(("Depósito", valor))
        print(f"Depósito realizado. Novo saldo: R$ {saldo:.2f}")
    else:
        print("O valor precisa ser maior que zero.")
    return saldo


def sacar(saldo, transacoes):
    valor = float(input("Digite o valor a sacar: "))
    if valor <= 0:
        print("O valor precisa ser maior que zero.")
    elif saldo >= valor:
        saldo -= valor
        transacoes.append(("Saque", valor))
        print(f"Saque realizado. Novo saldo: R$ {saldo:.2f}")
    else:
        print("Saldo insuficiente.")
    return saldo


def consultar_extrato(saldo, transacoes):
    print("Últimas transações:")
    if transacoes:
        for tipo, valor in transacoes[-5:]:
            print(f"{tipo}: R$ {valor:.2f}")
    else:
        print("Nenhuma transação realizada.")
    print(f"Saldo atual: R$ {saldo:.2f}")

print(input("Bem-vindo ao caixa eletrônico! Pressione Enter para continuar..."))
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        print()
        saldo = depositar(saldo, transacoes)
    elif opcao == "2":
        print()
        saldo = sacar(saldo, transacoes)
    elif opcao == "3":
        print()
        consultar_extrato(saldo, transacoes)
    elif opcao == "0":
        print("Obrigado por usar o caixa eletrônico.")
        break
    else:
        print("Opção inválida.")

# Quis colocar a opção de extrato para ver as últimas transações, mas não sei se podia fazer isso.
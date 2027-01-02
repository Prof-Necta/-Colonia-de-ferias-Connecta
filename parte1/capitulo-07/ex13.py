# 7.13 — Gerenciador de Tarefas organizado
# Reorganize em funções o Gerenciador de Tarefas do exercício 6.14:
# mostrar_menu(), listar_tarefas(tarefas), ler_indice(tarefas), concluir_tarefa(tarefas) e remover_tarefa(tarefas).

# 6.14 Resolução antiga:
lista_tarefas = []

while True:
    print("\n1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Concluir tarefa")
    print("4. Remover tarefa")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome da tarefa: ").strip()
        tarefa = {"nome": nome, "feita": False}
        lista_tarefas.append(tarefa)
    elif opcao == "2":
        if not lista_tarefas:
            print("A lista de tarefas está vazia.")
        else:
            for i, tarefa in enumerate(lista_tarefas, start=1):
                status = "[x]" if tarefa["feita"] else "[ ]"
                print(f"{i}. {status} {tarefa['nome']}")
    elif opcao == "3":
        if not lista_tarefas:
            print("A lista de tarefas está vazia.")
        else:
            try:
                numero = int(input("Digite o número da tarefa a concluir: "))
                if 1 <= numero <= len(lista_tarefas):
                    lista_tarefas[numero - 1]["feita"] = True
                else:
                    print("Número inválido.")
            except ValueError:
                print("Por favor, digite um número válido.")
    elif opcao == "4":
        if not lista_tarefas:
            print("A lista de tarefas está vazia.")
        else:
            try:
                numero = int(input("Digite o número da tarefa a remover: "))
                if 1 <= numero <= len(lista_tarefas):
                    lista_tarefas.pop(numero - 1)
                else:
                    print("Número inválido.")
            except ValueError:
                print("Por favor, digite um número válido.")
    elif opcao == "5":
        break
    else:
        print("Opção inválida.")

#Reorganizado em funções:
def mostrar_menu():
    print("\n1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Concluir tarefa")
    print("4. Remover tarefa")
    print("5. Sair")


def adicionar_tarefa(tarefas):
    nome = input("Digite o nome da tarefa: ").strip()
    if not nome:
        print("O nome da tarefa não pode ficar vazio.")
        return
    tarefas.append({"nome": nome, "feita": False})
    print("Tarefa adicionada.")


def listar_tarefas(tarefas):
    if not tarefas:
        print("A lista de tarefas está vazia.")
        return
    for i, tarefa in enumerate(tarefas, start=1):
        status = "[x]" if tarefa["feita"] else "[ ]"
        print(f"{i}. {status} {tarefa['nome']}")


def ler_indice(tarefas, mensagem = "Digite o número da tarefa: "):
    if not tarefas:
        print("A lista de tarefas está vazia.")
        return None
    try:
        numero = int(input(mensagem))
        if 1 <= numero <= len(tarefas):
            return numero - 1
        print("Número inválido.")
        return None
    except ValueError:
        print("Por favor, digite um número válido.")
        return None


def concluir_tarefa(tarefas):
    indice = ler_indice(tarefas, "Digite o número da tarefa a concluir: ")
    if indice is not None:
        tarefas[indice]["feita"] = True
        print("Tarefa marcada como concluída.")


def remover_tarefa(tarefas):
    indice = ler_indice(tarefas, "Digite o número da tarefa a remover: ")
    if indice is not None:
        removida = tarefas.pop(indice)
        print(f"Tarefa '{removida['nome']}' removida.")


def main():
    lista_tarefas = []
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            adicionar_tarefa(lista_tarefas)
        elif opcao == "2":
            listar_tarefas(lista_tarefas)
        elif opcao == "3":
            concluir_tarefa(lista_tarefas)
        elif opcao == "4":
            remover_tarefa(lista_tarefas)
        elif opcao == "5":
            break
        else:
            print("Opção inválida.")
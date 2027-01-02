# 6.14 — Gerenciador de Tarefas
# Faça um gerenciador de tarefas com menu, em que cada tarefa é um dicionário {"nome": ..., "feita": ...} guardado numa lista.
# 1. Adicionar: lê o nome (sem espaços sobrando) e acrescenta a tarefa, ainda não feita.
# 2. Listar: mostra as tarefas numeradas a partir de 1, com [ ] ou [x], ou avisa que a lista está vazia.
# 3. Concluir: lê o número da tarefa e a marca como feita (validar algarismos e se existe na lista).
# 4. Remover: lê o número e remove a tarefa com pop().

# Escreva sua solução abaixo:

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
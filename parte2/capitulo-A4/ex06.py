# A4.6 — Agenda com vários telefones
# Faça uma agenda em que cada nome guarda uma lista de telefones.
# A opção 1 cadastra um telefone (se o nome for novo, cria a lista; se já existir, acrescenta à lista);
# a opção 2 mostra a agenda inteira.

# Escreva sua solução abaixo:
print("Agenda de Telefones")
agenda = {}
while True:
    print("\nEscolha uma opção:")
    print("1 - Cadastrar telefone")
    print("2 - Mostrar agenda")
    print("3 - Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        nome = input("Digite o nome: ").strip()
        telefone = input("Digite o telefone: ").strip()
        if nome in agenda:
            substituir = input(
                f"{nome} já tem telefone(s). Deseja substituir? (s/n): "
            ).strip().lower()
            while substituir not in ("s", "n"):
                print("Resposta inválida. Digite s ou n.")
                substituir = input("Deseja substituir? (s/n): ").strip().lower()

            if substituir == "s":
                agenda[nome] = [telefone]
                print(f"Telefone substituído para {nome}.")
            else:
                agenda[nome].append(telefone)
                print(f"Telefone adicionado para {nome}.")
        else:
            agenda[nome] = [telefone]
            print(f"Telefone cadastrado para {nome}.")
    elif opcao == "2":
        print("\nAgenda completa:")
        for nome, telefones in agenda.items():
            print(f"{nome}: {', '.join(telefones)}")
    elif opcao == "3":
        print("Saindo da agenda.")
        break
    else:
        print("Opção inválida. Tente novamente.")
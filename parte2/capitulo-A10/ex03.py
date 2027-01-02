# A10.3 — Consulta segura
# Leia uma posição e mostre a fruta e o estoque dela.
# Trate três problemas com except: posição que não é número, posição fora da lista e fruta sem estoque cadastrado.

frutas = ["maçã", "banana", "uva"]
estoque = {"maçã": 10, "banana": 0}

# Escreva sua solução abaixo:
while True:
    try:
        posicao = int(input(f"Digite a posição da fruta (1 a {len(frutas)}): "))
        if not 1 <= posicao <= len(frutas):
            raise IndexError
        fruta = frutas[posicao - 1]
        quantidade = estoque[fruta]

    except ValueError:
        print("Digite um número inteiro.")
    except IndexError:
        print("Essa posição não existe na lista.")
    except KeyError:
        print("Essa fruta não tem estoque cadastrado.")
    else:
        print(f"{fruta}: {quantidade} unidades")
        print("Fim do programa.")
        break

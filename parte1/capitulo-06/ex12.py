# 6.12 — Agenda de telefones
# Crie um dicionário em que as chaves são nomes e os valores, telefones (como texto).
# Leia um nome e mostre o telefone, ou avise que a pessoa não está na agenda.

# Escreva sua solução abaixo:
lista_telefones = {
    "Lídia": "21991914538",
    "Diego": "31991107089",
    "Alex": "31984863680",
    "Caio": "48988480270",
    "Joyce": "31983004259",
    "Leandro": "31993399259",
    "Isabela": "31983164890"
    }

nome = input("Digite o nome da pessoa que deseja consultar: ").title()
if nome in lista_telefones:
    print(f"O telefone de {nome} é: {lista_telefones[nome]}.")
else:
    print(f"{nome} não está na agenda.")
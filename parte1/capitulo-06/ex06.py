# 6.6 — Lista de convidados
# A lista começa com ["Ana", "Bruno", "Carla", "Davi"].
# Pergunte quem não vai mais à festa e remova a pessoa com remove(), conferindo antes se o nome está na lista (in).
# Depois, a primeira pessoa da lista chega: tire-a da lista com pop(0) e mostre quem chegou e quem ainda falta chegar.

# Escreva sua solução abaixo:
convidados = ["Ana", "Bruno", "Carla", "Davi"]

nao_vai = input("Quem não vai mais à festa? ")
if nao_vai in convidados:
    convidados.remove(nao_vai)

chegou = convidados.pop(0)
print(f"{chegou} chegou!")
print(f"ainda faltam {len(convidados)} convidados.")
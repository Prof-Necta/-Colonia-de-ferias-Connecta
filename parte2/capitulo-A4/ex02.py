# A4.2 — Boletim com items()
# Mostre cada matéria com a nota, a média e a matéria com a maior nota, usando items().

boletim = {"Matemática": 8.5, "Português": 7.0, "Ciências": 9.5, "História": 6.0}

# Escreva sua solução abaixo:
itens = boletim.items()
for materia, nota in itens:
    print(f"{materia}: {nota:.1f}")

notas = [nota for _, nota in itens]
media = sum(notas) / len(notas)
print(f"Média do boletim: {media:.1f}")

melhor_materia = max(boletim.items(), key=lambda x: x[1])
print(f"Melhor matéria: {melhor_materia[0]} com nota {melhor_materia[1]:.1f}")
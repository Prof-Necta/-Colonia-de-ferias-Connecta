# 5.12 — De for para while (ex12b.py)
# Reescreva com while. A saída tem de continuar igual.

for dia in range(1, 4):
    print("Dia", dia, "de estudo")

# Código reescrito com while:
print()

dia = 1
while dia <= 3:
    print("Dia", dia, "de estudo")
    dia = 1 + dia
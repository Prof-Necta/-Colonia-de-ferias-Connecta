# 5.12 — De while para for (ex12a.py)
# Reescreva com for. A saída tem de continuar igual.

i = 1
while i <= 5:
    print(i * 10)
    i = i + 1

# Código reescrito com for:
for i in range(1, 6):
    print(i * 10)
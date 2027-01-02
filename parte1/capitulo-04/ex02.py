# 4.2 — Positivo, negativo ou zero
# Leia um número (que pode ter casas decimais) e informe se ele é positivo, negativo ou zero. Use if, elif e else.

# Escreva sua solução abaixo:
num = float(input("Digite um número: "))
if num > 0:
    print(f"O número {num} é positivo.")
elif num < 0:
    print(f"O número {num} é negativo.")
else:
    print(f"O número {num} é zero.")
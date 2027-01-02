# A11.1 — Círculos e triângulos
# Leia o raio de um círculo e mostre a área (pi * raio^2) e o comprimento (2 * pi * raio).
# Depois, leia os dois catetos de um triângulo retângulo e mostre a hipotenusa (raiz quadrada de a^2 + b^2).
# Use math.pi e math.sqrt() e mostre tudo com duas casas decimais.

# Escreva sua solução abaixo:
import math

def area_do_circulo(raio):
    return math.pi * raio**2


def perimetro(raio):
    return 2 * math.pi * raio


def hipotenusa(cateto1, cateto2):
    return math.sqrt(cateto1**2 + cateto2**2)


raio = float(input("Digite o raio do círculo: "))
area = area_do_circulo(raio)
perimetro = perimetro(raio)

print(f"Área do círculo: {area:.2f}")
print(f"Comprimento do círculo: {perimetro:.2f}")

cateto1 = float(input("Digite o valor do primeiro cateto: "))
cateto2 = float(input("Digite o valor do segundo cateto: "))

resultado_hipotenusa = hipotenusa(cateto1, cateto2)
print(f"Hipotenusa: {resultado_hipotenusa:.2f}")

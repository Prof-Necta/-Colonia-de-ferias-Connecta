# A7.5 — Encurte o código
# Reescreva o programa usando o operador ternário nos dois if/else e uma função com *args no lugar da soma repetida.
# A saída tem de continuar igual.

idade = 17
if idade >= 18:
    categoria = "adulto"
else:
    categoria = "jovem"
print(categoria)

total = 0
for valor in [4.5, 7, 6.25]:
    total = total + valor
if total > 15:
    aviso = "acima do limite"
else:
    aviso = "dentro do limite"
print(total, aviso)

#Versão encurtada:
def somar(*valores):
    return sum(valores)

idade = 17
categoria = "adulto" if idade >= 18 else "jovem"
print(categoria)

total = somar(4.5, 7, 6.25)
aviso = "acima do limite" if total > 15 else "dentro do limite"
print(total, aviso)
# 3.12 — Número ao contrário
# Leia um número inteiro de três dígitos e mostre o número ao contrário, usando só operações matemáticas (// e %), sem transformar em texto.

# Escreva sua solução abaixo:
numero3digitos = int(input("Digite um número inteiro de três dígitos: "))
centena = numero3digitos // 100
dezena = (numero3digitos // 10) % 10
unidade = numero3digitos % 10
numero_contrario = unidade * 100 + dezena * 10 + centena
print(f"O número ao contrário é: {numero_contrario}")

# Para qualquer número inteiro, você pode usar a abordagem de converter o número em string e inverter a string. Aqui está um exemplo:
numero_ao_contrario2 = int(str(numero3digitos)[::-1])
print(f"O número ao contrário é: {numero_ao_contrario2}")

# Outra abordagem é usar operações matemáticas para extrair cada dígito e reconstruir o número ao contrário. Aqui está um exemplo:
print(f"O número ao contrário é:{centena}{dezena}{unidade}")
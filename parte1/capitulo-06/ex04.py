# 6.4 — Boletim em números
# Comece com a lista notas = [7.5, 9.0, 6.0, 8.5, 10.0].
# Percorra a lista com for e calcule a soma, a média, a maior e a menor nota. Não use sum(), max() nem min().

notas = [7.5, 9.0, 6.0, 8.5, 10.0]

# Escreva sua solução abaixo:
soma = 0
maior_nota = notas[0]
menor_nota = notas[0]
for nota in notas:
    soma = nota + soma
    if nota > maior_nota:
        maior_nota = nota
    if nota < menor_nota:
        menor_nota = nota

media = soma / len(notas)
print("Soma das notas:", soma)
print("Média das notas:", media)
print("Maior nota:", maior_nota)
print("Menor nota:", menor_nota)
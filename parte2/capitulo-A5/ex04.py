# A5.4 — Letras em comum
# Leia duas palavras e mostre, em ordem alfabética, as letras que aparecem nas duas e as letras que aparecem em só uma delas.
# Não diferencie maiúsculas de minúsculas.

# Escreva sua solução abaixo:
palavra1 = input("Digite a primeira palavra: ").strip().lower()
palavra2 = input("Digite a segunda palavra: ").strip().lower()

letras_palavra1 = set(palavra1)
letras_palavra2 = set(palavra2)

letras_em_comum = letras_palavra1 & letras_palavra2
letras_somente_palavra1 = letras_palavra1 - letras_palavra2
letras_somente_palavra2 = letras_palavra2 - letras_palavra1

print("Letras em comum (em ordem alfabética):")
for letra in sorted(letras_em_comum):
    print(f"  {letra}")
print("Letras que aparecem só na primeira palavra (em ordem alfabética):")
for letra in sorted(letras_somente_palavra1):
    print(f"  {letra}")
print("Letras que aparecem só na segunda palavra (em ordem alfabética):")
for letra in sorted(letras_somente_palavra2):
    print(f"  {letra}")
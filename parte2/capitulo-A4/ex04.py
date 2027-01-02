# A4.4 — Apuração dos votos
# Leia votos até alguém digitar fim. Os nomes devem ser contados sem diferenciar maiúsculas e sem espaços nas pontas.
# Mostre o total de cada candidato e o vencedor.

# Escreva sua solução abaixo:

contagem = {}

while True:
    voto = input("Digite o nome do candidato (ou 'fim' para encerrar): ").strip().lower()
    if voto == "fim":
        break
    if voto in contagem:
        contagem[voto] += 1
    else:
        contagem[voto] = 1

for candidato, votos in contagem.items():
    print(f"{candidato}: {votos}")

vencedor = max(contagem, key=contagem.get)
print(f"Vencedor: {vencedor} com {contagem[vencedor]} votos")
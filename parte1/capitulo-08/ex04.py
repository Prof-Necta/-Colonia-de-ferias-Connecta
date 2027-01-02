# 8.4 — Placar do campeonato
# Requisitos:
# - Três times (Leões, Tigres e Águias) jogam uma vez entre si. Os jogos ficam numa lista de tuplas (casa, visitante).
# - Para cada jogo, leia os gols dos dois times. Vitória vale 3 pontos, empate vale 1 e derrota, 0.
# - Guarde a campanha de cada time num dicionário (pontos, vitórias, empates e derrotas).
# - No final, mostre a tabela e o campeão: o time com mais pontos.

# Escreva sua solução abaixo:
times = [{"nome": "Leões", "gols": 0},
    {"nome": "Águias", "gols": 0},
    {"nome": "Tigres", "gols": 0},]
jogos = [
    (times[0], times[1]),
    (times[1], times[2]),
    (times[2], times[0]),
    (times[0], times[2]),
    (times[1], times[0]),
    (times[2], times[1]),
]
campanha = {
    time["nome"]: {"pontos": 0, "vitórias": 0, "empates": 0, "derrotas": 0}
    for time in times
}

def calcular_resultado(gols_casa, gols_visitante):
    if gols_casa > gols_visitante:
        return 3, 0  # Vitória do time da casa
    elif gols_casa < gols_visitante:
        return 0, 3  # Vitória do time visitante
    else:
        return 1, 1  # Empate

print("CAMPEONATO SELVAGEM")
for numero, (time_casa, time_visitante) in enumerate(jogos, start=1):
    print(f"\n{numero}º jogo - {time_casa['nome']} x {time_visitante['nome']}")
    gols_casa = int(input("Digite os gols do time da casa: "))
    gols_visitante = int(input("Digite os gols do time visitante: "))

    time_casa["gols"] += gols_casa
    time_visitante["gols"] += gols_visitante
    nome_casa = time_casa["nome"]
    nome_visitante = time_visitante["nome"]
    pontos_casa, pontos_visitante = calcular_resultado(gols_casa, gols_visitante)
    campanha[nome_casa]["pontos"] += pontos_casa
    campanha[nome_visitante]["pontos"] += pontos_visitante

    if pontos_casa == 3:
        campanha[nome_casa]["vitórias"] += 1
        campanha[nome_visitante]["derrotas"] += 1
    elif pontos_visitante == 3:
        campanha[nome_visitante]["vitórias"] += 1
        campanha[nome_casa]["derrotas"] += 1
    else:
        campanha[nome_casa]["empates"] += 1
        campanha[nome_visitante]["empates"] += 1

# Exibir a tabela do campeonato
print("\n=== TABELA DO CAMPEONATO ===")
for time, stats in campanha.items():
    print(f"{time}: {stats['pontos']} pontos ({stats['vitórias']} vitórias, {stats['empates']} empates, {stats['derrotas']} derrotas)")

print("\n=== GOLS MARCADOS ===")
for time in times:
    print(f"{time['nome']}: {time['gols']} gols")

# Determinar o campeão
campeao = max(campanha, key=lambda time: campanha[time]["pontos"])
print(f"\nO campeão é o {campeao} com {campanha[campeao]['pontos']} pontos!")
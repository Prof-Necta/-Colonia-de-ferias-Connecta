# 8.2 — Quiz da colônia
# Requisitos:
# - Guarde as perguntas numa lista de dicionários, cada uma com a pergunta, a lista de opções e a letra da resposta certa.
# - Uma função mostra a pergunta e as opções e só aceita as respostas a, b ou c (com ou sem espaços e maiúsculas).
# - No final, mostre quantas perguntas a pessoa acertou e o aproveitamento em porcentagem.

# Escreva sua solução abaixo:
quiz = [{"pergunta": "Qual função mostra uma mensagem na tela?", "opções": ["a) input()", "b) print()", "c) len()"], "resposta": "b"},
        {"pergunta": "Qual é o resultado de 7 // 2?", "opções": ["a) 3", "b) 3.5", "c) 1"], "resposta": "a"},
        {"pergunta": "Qual palavra cria uma função?", "opções": ["a) return", "b) for", "c) def"], "resposta": "c"},
        {"pergunta": "Qual é o índice do primeiro item de uma lista?", "opções": ["a) 1", "b) 0", "c) -1"], "resposta": "b"}]

def fazer_pergunta(pergunta):
    print(pergunta["pergunta"])
    for opcao in pergunta["opções"]:
        print(opcao)
    resposta = input("Digite a letra da resposta (a, b ou c): ").strip().lower()
    while resposta not in ["a", "b", "c"]:
        print("Resposta inválida. Digite apenas a, b ou c.")
        resposta = input("Digite a letra da resposta (a, b ou c): ").strip().lower()
    return resposta == pergunta["resposta"]

print("=== QUIZ DA COLÔNIA ===\n")
acertos = 0
for i, pergunta in enumerate(quiz, start=1):
    print(f"Pergunta {i} de {len(quiz)}")
    if fazer_pergunta(pergunta):
        print("Acertou!")
        acertos += 1
    else:
        print(f"Errou! A resposta correta era '{pergunta['resposta']}'.")
    print()

print(f"Você acertou {acertos} de {len(quiz)} perguntas.")
print(f"Seu aproveitamento foi de {(acertos/len(quiz))*100:.2f}%.")
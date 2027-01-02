# 4.9 — Meia-entrada no cinema
# O ingresso custa R$ 40. Pagam meia-entrada os estudantes ou as pessoas com 60 anos ou mais.
# Leia a idade e pergunte se a pessoa é estudante (s ou n). Depois, mostre o valor que ela vai pagar.

# Escreva sua solução abaixo:
preco_ingresso1 = 40
idade = int(input("Digite a idade da pessoa: "))
estudante = input("A pessoa é estudante? (s/n): ").strip().lower
if idade >= 60 or estudante == 's':
    print(f"O valor do ingresso é R$ {preco_ingresso1 / 2:.2f}.")

# Solução com suporte a idade por extenso (até 120) e validação de entrada.
preco_ingresso2 = 40

unidades = {
    "um": 1, "uma": 1,
    "dois": 2, "duas": 2,
    "três": 3, "tres": 3,
    "quatro": 4,
    "cinco": 5,
    "seis": 6,
    "sete": 7,
    "oito": 8,
    "nove": 9,
}
dezenas = {
    "vinte": 20,
    "trinta": 30,
    "quarenta": 40,
    "cinquenta": 50,
    "sessenta": 60,
    "setenta": 70,
    "oitenta": 80,
    "noventa": 90,
}
numeros = {
    "zero": 0,
    **unidades,
    "dez": 10,
    "onze": 11,
    "doze": 12,
    "treze": 13,
    "quatorze": 14,
    "catorze": 14,
    "quinze": 15,
    "dezesseis": 16,
    "dezasseis": 16,
    "dezessete": 17,
    "dezoito": 18,
    "dezenove": 19,
    **dezenas,
    "cem": 100,
}


def converter_idade_por_extenso(texto):
    texto = " ".join(texto.lower().split())
    if texto in numeros:
        return numeros[texto]

    if texto.startswith("cento e "):
        complemento = numeros.get(texto[len("cento e "):])
        if complemento is not None and 1 <= complemento <= 20:
            return 100 + complemento
        return None

    partes = texto.split(" e ")
    if len(partes) == 2 and partes[0] in dezenas and partes[1] in unidades:
        return dezenas[partes[0]] + unidades[partes[1]]

    return None


while True:
    idade_informada = input("Digite a idade da pessoa: ").strip()
    try:
        idade = int(idade_informada)
    except ValueError:
        idade = converter_idade_por_extenso(idade_informada)

    if idade is None:
        print("Digite a idade como número ou por extenso (até cento e vinte).")
    elif idade <= 0:
        print("A idade precisa ser maior que zero.")
    else:
        break

while True:
    estudante = input("A pessoa é estudante? (s/n): ").strip().lower()
    if estudante in ("s", "sim"):
        estudante = "s"
        break
    if estudante in ("n", "não", "nao"):
        estudante = "n"
        break
    print("Resposta inválida. Digite s ou n.")

if idade >= 60 or estudante == 's':
    print(f"O valor do ingresso é R$ {preco_ingresso2 / 2:.2f}.")
else:
    print(f"O valor do ingresso é R$ {preco_ingresso2:.2f}.")
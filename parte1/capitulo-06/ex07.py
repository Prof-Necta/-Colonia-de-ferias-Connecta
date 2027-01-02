# 6.7 — Só números, por favor
# Leia a idade até ela ser um número válido. Tire os espaços do começo e do fim com strip() e confira com isdecimal() se sobraram só algarismos.

# Escreva sua solução abaixo:
idade = input("Digite sua idade: ").strip()
while not idade.isdecimal():
    print("Idade inválida. Digite apenas números inteiros.")
    idade = input("Digite sua idade: ").strip()

print(f"Sua idade é: {idade}")
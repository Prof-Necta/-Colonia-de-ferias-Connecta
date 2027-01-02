# A7.1 — Bom dia, boa tarde
# Crie a função saudacao(nome, periodo="dia") e use-a para mostrar as três mensagens (Bom dia, Ana! / Boa tarde, Bruno! / Boa noite, Carla!).
# Na terceira chamada, use argumentos nomeados.

# Escreva sua solução abaixo:
def saudacao(nome, periodo="dia"):
    if periodo == "dia":
        print(f"Bom dia, {nome}!")
    elif periodo == "tarde":
        print(f"Boa tarde, {nome}!")
    elif periodo == "noite":
        print(f"Boa noite, {nome}!")
    else:
        print(f"Olá, {nome}!")

saudacao("Ana")
saudacao("Bruno", "tarde")
saudacao(nome="Carla", periodo="noite")
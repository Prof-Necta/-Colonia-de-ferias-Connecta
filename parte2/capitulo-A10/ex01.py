# A10.1 — Leitura à prova de erros
# Crie a função ler_inteiro(pergunta), que repete a pergunta até a pessoa digitar um número inteiro e devolve o número.
# Use a função para ler a idade e o ano de nascimento.

# Escreva sua solução abaixo:

def ler_inteiro(pergunta):
    while True:
        try:
            numero = int(input(pergunta))
            return numero
        except ValueError:
            print("Valor inválido. Por favor, digite um número inteiro.")


idade = ler_inteiro("Digite sua idade: ")
ano_nascimento = ler_inteiro("Digite seu ano de nascimento: ")
print(f"Idade: {idade} | Ano de nascimento: {ano_nascimento}")
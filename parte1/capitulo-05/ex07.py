# 5.7 — Três tentativas
# A senha do sistema é ferias2026. A pessoa tem três tentativas.
# Se acertar, o acesso é liberado e o laço termina (break). Se errar as três, o acesso é bloqueado.

# Escreva sua solução abaixo:
senha_correta = "ferias2026"
tentativas = 0
while tentativas < 3:
    senha_digitada = input("Digite a senha: ")
    tentativas = 1 + tentativas
    if senha_digitada == senha_correta:
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta.")
else:
    print("Acesso bloqueado.")
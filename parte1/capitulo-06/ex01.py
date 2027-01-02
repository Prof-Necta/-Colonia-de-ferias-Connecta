# 6.1 — Meus filmes favoritos
# Crie uma lista com 5 filmes. Mostre o primeiro, o último, a quantidade e, depois, todos os filmes com um for.

# Escreva sua solução abaixo:
filmes = ["Clube da Luta", "O Homem Bicentenário", "Matrix", "O Princepe do Egito", "Brilho Eterno de Uma Mente Sem Lembranças"]
print("Primeiro filme:", filmes[0])
print("Último filme:", filmes[+4])
print("Quantidade de filmes:", len(filmes))
print("Todos os filmes:")
for filme in filmes:
    print(filme)
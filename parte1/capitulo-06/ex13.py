# 6.13 — Livros da estante
# Mostre os livros numerados, com a situação de cada um, e quantos já foram lidos.

livros = [
    {"titulo": "O Pequeno Príncipe", "lido": True},
    {"titulo": "Dom Casmurro", "lido": False},
    {"titulo": "Harry Potter", "lido": True},
]

# Escreva sua solução abaixo:
for i, livro in enumerate(livros, start=1):
    situacao = "Lido" if livro["lido"] else "Não lido"
    print(f"{i}. {livro['titulo']} - {situacao}")

lidos = sum(1 for livro in livros if livro["lido"])
print(f"Total de livros lidos: {lidos}")
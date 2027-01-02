# A1.5 — Validador de CEP
# Um CEP tem 8 algarismos e pode ser digitado com ou sem o traço: 01310-100 ou 01310100.
# Leia um CEP e, se for válido, mostre-o sempre no formato com traço.
# Tire os espaços e o traço, confira o tamanho com len() e use isdigit(). Para montar o formato, use fatiamento.

# Escreva sua solução abaixo:
print("Digite um CEP:")
cep = input().replace(" ", "").replace("-", "")
if len(cep) == 8 and cep.isdigit():
    print(f"CEP válido: {cep[:5]}-{cep[5:]}")
else:
    print("CEP inválido.")
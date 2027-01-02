# A2.3 — Fila de atendimento
# A fila começa com ["Ana", "Bruno", "Carla"]. Faça, nesta ordem:
# 1. coloque "Dona Neide" (atendimento prioritário) no início da fila;
# 2. acrescente a nova turma ["Davi", "Elis"] no fim, de uma vez;
# 3. atenda a primeira pessoa (tire-a da fila);
# 4. mostre quantas pessoas ainda estão esperando.

fila = ["Ana", "Bruno", "Carla"]

# Escreva sua solução abaixo:
fila.insert(0, "Dona Neide")  # Atendimento prioritário
print(f"Fila atualizada: {fila}")
fila.extend(["Davi", "Elis"])
print(f"Fila atualizada: {fila}")
fila.pop(0)  # Atende a primeira pessoa
print(f"Fila atualizada: {fila}")
print(f"Pessoas ainda esperando: {len(fila)}")
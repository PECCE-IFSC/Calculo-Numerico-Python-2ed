import numpy as np

# Matriz de coeficientes
A = np.array([[20, 10],
              [10, 20]])

# Vetor de termos independentes
b = np.array([100, 100])

# Resolver o sistema
solucao = np.linalg.solve(A, b)

# Imprimir as soluções
print(f"Solução do sistema: I1 = {solucao[0]:.4f}, I2 = {solucao[1]:.4f}")

# Soma das soluções
soma_solucoes = solucao[0] + solucao[1]
print(f"Corrente em R3: {soma_solucoes:.4f}")
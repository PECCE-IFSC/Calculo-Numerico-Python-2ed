import numpy as np

# Definição da matriz dos coeficientes
A = np.array([
    [6, -3, -3, 0, 0],
    [-3, 6, 0, -3, 0],
    [-3, 0, 6, -1, -2],
    [0, -3, -1, 5, 0],
    [0, 0, -2, 0, 3]
], dtype=float)

# Vetor dos termos independentes
b = np.array([0, 6, 0, 2, -3], dtype=float)

# Resolvendo o sistema
V = np.linalg.solve(A, b)

# Exibindo a solução
print("Solução do sistema:")
print(V)

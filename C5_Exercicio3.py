import numpy as np

# Matrizes
A = np.array([[0.250, -0.167],
              [-0.167, 0.208]])
b = np.array([7, 3])

# Resolvendo o sistema
V = np.linalg.solve(A, b)

# Resultados
print(f"V1 = {V[0]:.2f} V")
print(f"V2 = {V[1]:.2f} V")

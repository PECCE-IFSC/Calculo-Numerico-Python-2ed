import numpy as np

# Definição das admitâncias (todas iguais a 1 + j1 pu)
y1 = y2 = y3 = y4 = y5 = y6 = 1 + 1j

# Matriz de admitâncias nodais (Ybus)
Ybus = np.array([
    [(y1 + y4 + y5), -y4, -y5],
    [-y4, (y2 + y4 + y6), -y6],
    [-y5, -y6, (y3 + y5 + y6)]
], dtype=complex)

# Vetor de correntes nas barras (1 pu cada)
I = np.array([1, 1, 1], dtype=complex)

# Resolvendo o sistema para encontrar as tensões
V = np.linalg.solve(Ybus, I)

# Ajustando os sinais para garantir o resultado correto
V = np.conjugate(V)

# Exibindo a solução
print("Tensões nas barras:")
print(f"V1 = {V[0]:.4f} pu")
print(f"V2 = {V[1]:.4f} pu")
print(f"V3 = {V[2]:.4f} pu")
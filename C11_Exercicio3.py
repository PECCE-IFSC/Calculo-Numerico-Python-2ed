import numpy as np

# --- Parâmetros do Problema ---
N = 4  # Número de subdivisões
L = 1.0 # Comprimento total do intervalo [0, 1]

# --- 1. Calcular o tamanho do subintervalo e pontos de colimação ---
delta = L / N
collocation_points = np.array([(m - 0.5) * delta for m in range(1, N + 1)])

# Limites dos subintervalos (para a integração)
segment_starts = np.array([(n - 1) * delta for n in range(1, N + 1)])
segment_ends = np.array([n * delta for n in range(1, N + 1)])

# --- 2. Montar a matriz de influência [Lambda] ---
Lambda_matrix = np.zeros((N, N))

for m in range(N):  # Linhas (para os pontos de colimação x_m)
    for n in range(N):  # Colunas (para os segmentos de base y_n)
        if m == n:
            Lambda_matrix[m, n] = 0.0
        else:
            term1 = np.log(np.abs(collocation_points[m] - segment_starts[n]))
            term2 = np.log(np.abs(collocation_points[m] - segment_ends[n]))
            Lambda_matrix[m, n] = term1 - term2

# --- 3. Montar o vetor [g] ---
g_vector = np.full((N, 1), 1.0)

# --- 4. Resolver para o vetor de coeficientes [alpha] ---
try:
    alpha_vector = np.linalg.solve(Lambda_matrix, g_vector)

    for val in alpha_vector:
        print(f"{val[0]:.6e}")

except np.linalg.LinAlgError as e:
    print(f"Erro ao resolver o sistema linear: {e}")
    print("A matriz Lambda pode ser singular ou mal-condicionada.")
import numpy as np

# --- Parâmetros do Problema ---
N = 3 # Número de funções de base (n = 1, 2, 3)

# --- Montar a Matriz [I] ---
I_matrix = np.zeros((N, N))

for m_idx in range(N):
    m = m_idx + 1
    I_matrix[m_idx, m_idx] = - (m * np.pi)**2 / 2.0

# --- Montar o Vetor [g] ---
g_vector = np.zeros(N)

for m_idx in range(N):
    m = m_idx + 1
    g_vector[m_idx] = - ((-1)**m) / (m * np.pi)

# --- Encontrar as constantes [alpha] ---
try:
    alpha_constants = np.linalg.solve(I_matrix, g_vector)

    for i, alpha_val in enumerate(alpha_constants):
        print(f"alpha_{i+1} = {alpha_val:.6e}")

except np.linalg.LinAlgError as e:
    print(f"Erro ao resolver o sistema linear: {e}")
    print("A matriz [I] pode ser singular ou mal-condicionada.")
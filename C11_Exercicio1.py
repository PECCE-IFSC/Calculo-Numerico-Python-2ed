import numpy as np

# Constantes
epsilon0 = 8.854e-12  # permissividade do vácuo (F/m)
delta_V = 2  # diferença de potencial entre as placas (V)

def calcula_capacitancia(N):
    n = int(np.sqrt(N))  # Número de subdivisões por lado
    delta_l = 1 / n  # comprimento de cada subárea
    A = np.zeros((2 * N, 2 * N))
    posicoes = []

    # Geração das posições dos centros das subáreas
    for z in [-0.5, 0.5]:  # Placa inferior (-1V) e superior (+1V)
        for i in range(n):
            for j in range(n):
                x = (i + 0.5) * delta_l
                y = (j + 0.5) * delta_l
                posicoes.append((x, y, z))

    # Cálculo da matriz Aij
    for i in range(2 * N):
        xi, yi, zi = posicoes[i]
        for j in range(2 * N):
            xj, yj, zj = posicoes[j]
            if i == j:
                A[i, j] = delta_l / (np.pi * epsilon0) * np.log(1 + np.sqrt(2))
            else:
                Rij = np.sqrt((xj - xi)**2 + (yj - yi)**2 + (zj - zi)**2)
                A[i, j] = delta_l**2 / (4 * np.pi * epsilon0 * Rij)

    # Vetor de tensões
    V = np.array([1] * N + [-1] * N)

    # Resolve o sistema linear A * rho = V para encontrar densidade de carga
    rho = np.linalg.solve(A, V)

    # Cálculo da carga total na placa superior (soma das N primeiros rhos)
    q = np.sum(rho[:N]) * delta_l**2

    # Capacitância
    C = q / delta_V

    return C * 1e12  # em pF

# Cálculo para diferentes valores de N
capacitancias = {N: calcula_capacitancia(N) for N in [9, 25, 100]}
capacitancias

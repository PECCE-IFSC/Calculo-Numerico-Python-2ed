import numpy as np

# Parâmetros
L = 1.0  # comprimento do fio
a = 1e-3 # raio do fio
N = 5    # número de segmentos
V0 = 1   # potencial

delta = L / N
y = np.linspace(delta/2, L - delta/2, N) # pontos médios

# Construção da matriz A (Lambda)
A = np.zeros((N, N))
for m in range(N):
    for n in range(N):
        if m != n:
            A[m, n] = delta / (y[m] - y[n]) # SEM abs()
        else:
            A[m, n] = delta * np.log(2 * delta / a) # SEM (delta / a) na frente do log

# Vetor B
B = np.ones(N) * V0

# Solução
rho = np.linalg.solve(A, B)

print("Densidade de carga linear (rho_L):")
print(rho)
import numpy as np

def resolver_exercicio1_correto(N, L=1.0, a=1e-3, V0=1):
    delta = L / N
    y = np.linspace(delta / 2, L - delta / 2, N)

    A = np.zeros((N, N))
    for m in range(N):
        for n in range(N):
            if m != n:
                # Corrigido: SEM abs() no denominador
                A[m, n] = delta / (y[m] - y[n])
            else:
                # Corrigido: APENAS delta multiplicando o log
                A[m, n] = delta * np.log(2 * delta / a)

    B = np.ones(N) * V0
    rho = np.linalg.solve(A, B)
    return y, rho

# Exemplo de uso com a função corrigida
for N in [3, 5, 7]:
    y_centers, rho_values = resolver_exercicio1_correto(N)
    print(f"\n--- N = {N} ---")
    print("Posições dos centros dos segmentos (y):")
    print(np.round(y_centers, 4))
    print("Densidade de carga (rho_L):")
    print(np.round(rho_values, 4))
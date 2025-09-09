import numpy as np

# Definindo a função f(beta)
def f(beta, theta):
    return np.sin(beta - theta) + np.sin(theta) * np.exp(-beta / np.tan(theta))

# Definindo a derivada da função f'(beta)
def f_prime(beta, theta):
    return np.cos(beta - theta) - np.cos(theta) * np.exp(-beta / np.tan(theta))

# Método de Newton-Raphson
def newton_raphson(beta0, theta, tol=1e-10, max_iter=1000):
    beta = beta0
    for i in range(max_iter):
        f_val = f(beta, theta)
        f_prime_val = f_prime(beta, theta)
        if abs(f_prime_val) < tol:  # Evita divisão por zero
            break
        beta_new = beta - f_val / f_prime_val
        if abs(beta_new - beta) < tol:
            return beta_new
        beta = beta_new
    return beta

# Parâmetros do problema
theta = np.pi / 4  # Valor de theta (45 graus)
beta0 = 3.703  # Chute inicial

# Encontrando o ângulo beta
beta_solution_rad = newton_raphson(beta0, theta)

# Convertendo o resultado para graus
beta_solution_deg = np.degrees(beta_solution_rad)

print(f"O ângulo beta onde a corrente Id se anula é: {beta_solution_deg:.4f} graus")
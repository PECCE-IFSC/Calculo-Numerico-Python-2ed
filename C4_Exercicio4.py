from scipy.optimize import fsolve
import numpy as np

# Definindo a função
def func4(x):
    return x**3 * np.exp(-x) - 4*x + 2

# Estimativa inicial
x0 = 0.8

# Resolvendo
raiz4 = fsolve(func4, x0)[0]

# Resultado
print("Exercício 4 - Raiz da equação transcendental:")
print(f"x ≈ {raiz4:.4f}")

from scipy.optimize import fsolve
import numpy as np

# Definindo a função
def func5(x):
    return x * np.exp(x) - 2

# Estimativa inicial
x0 = 0.8

# Resolvendo
raiz5 = fsolve(func5, x0)[0]

# Resultado
print("Exercício 5 - Raiz da equação transcendental:")
print(f"x ≈ {raiz5:.4f}")

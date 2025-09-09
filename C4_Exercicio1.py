import numpy as np
from scipy.optimize import fsolve

# Definição dos parâmetros
d = 500  # distância entre as torres em metros
f_max = 50  # flecha máxima permitida em metros

# Função f(C) baseada no modelo da catenária
def f(C):
    return C * (np.cosh(d / (2 * C)) - 1) - f_max

# Chute inicial ajustado
C0 = 600  # valor inicial para C

# Usando fsolve para encontrar a raiz de f(C)
C_solution = fsolve(f, C0)

C_solution[0]

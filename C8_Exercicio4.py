import numpy as np
from scipy.integrate import quad, trapezoid
from math import exp, sqrt, pi

# Definições
a = 0.8

# Função a ser integrada
def f_erf(x):
    return np.exp(-x**2)

# (a) Quadratura de Gauss com dois pontos
def gauss_2pts_integral(f, a):
    x_i = np.array([-1/np.sqrt(3), 1/np.sqrt(3)])
    w_i = np.array([1, 1])
    result = 0
    for i in range(2):
        x_mapped = (a/2) * x_i[i] + (a/2)
        result += w_i[i] * f(x_mapped)
    return (a/2) * result

I_gauss = (2/sqrt(pi)) * gauss_2pts_integral(f_erf, a)

# (b) Regra do trapézio
x_vals = np.linspace(0, a, 1000)
y_vals = f_erf(x_vals)
I_trapz = (2/sqrt(pi)) * trapezoid(y_vals, x_vals)

# (c) Quadratura adaptativa
I_quad, _ = quad(lambda x: np.exp(-x**2), 0, a)
I_quad *= 2/sqrt(pi)

# Saída
print("Exercício 4 - Aproximações de erf(1.5):")
print(f"(a) Gauss 2 pontos: {I_gauss:.6f}")
print(f"(b) Trapézio:       {I_trapz:.6f}")
print(f"(c) Quad (preciso): {I_quad:.6f}")

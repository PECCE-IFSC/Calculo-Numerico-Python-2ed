import numpy as np
from scipy.integrate import quad, trapezoid

# Funções dadas
def Q(t):
    return 3 + 2*np.cos(0.5*t)**2

def c(t):
    return 2*np.exp(-0.2*t) + 3*np.exp(0.25*t)

def integrand(t):
    return Q(t) * c(t)

# Intervalo de tempo
t1 = 3  # minutos
t2 = 10  # minutos

# (a) Integração precisa com quad
massa, _ = quad(integrand, t1, t2)

# (b) Integração pela regra do trapézio
t_vals = np.linspace(t1, t2, 1000)
y_vals = integrand(t_vals)
massa_trapz = trapezoid(y_vals, t_vals)

# Saída
print("Exercício 5 - Massa total transportada:")
print(f"(a) Quad (preciso): {massa:.4f} unidades")
print(f"(b) Trapézio:       {massa_trapz:.4f} unidades")

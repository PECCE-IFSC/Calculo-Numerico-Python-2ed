import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Definindo a equação diferencial dy/dx = y * x^2 - 1.1 * y
def dydx(x, y):
    return y * x**2 + x + 2 * y

# Condição inicial
y0 = [2]

# Intervalo de solução
x_span = (1, 3)
x_eval = np.linspace(1, 2, 200)

# Resolvendo a EDO numericamente
sol = solve_ivp(dydx, x_span, y0, t_eval=x_eval)

# Plotando a solução
plt.plot(sol.t, sol.y[0], label='y(x)', color='blue')
plt.title("Solução da EDO: dy/dx = yx² + x - 2y")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()
plt.show()

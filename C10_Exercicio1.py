import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parâmetros do circuito
R = 10  # Resistência (Ohms)
L = 1   # Indutância (Henries)
V = 100 # Tensão (Volts)

def rlc_ode(t, I):
    """Equação diferencial do circuito RLC série."""
    return (V - R * I) / L

# Condição inicial (L sem energia inicial significa I(0) = 0)
I0 = [0]

# Intervalo de tempo para a simulação
t_span = (0, 1)  # Simular de 0 a 1 segundo
t_eval = np.linspace(0, 1, 100)  # Pontos para avaliação

# Resolver a EDO usando solve_ivp
sol = solve_ivp(rlc_ode, t_span, I0, t_eval=t_eval, method='RK45')

# Resultado para t = 1s
I_1s = sol.y[0, -1]
print(f"Corrente no tempo t = 1s: {I_1s:.4f} A")

# Plotando a solução
plt.figure(figsize=(8, 5))
plt.plot(sol.t, sol.y[0], label='Corrente I(t)', color='b')
plt.xlabel('Tempo (s)')
plt.ylabel('Corrente (A)')
plt.title('Solução numérica para a corrente no circuito RLC')
plt.legend()
plt.grid()
plt.show()
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parâmetros do circuito
R = 10      # Resistência (Ohms)
L = 1       # Indutância (Henries)
C = 1e-6    # Capacitância (Farads)
V_C0 = 10   # Tensão inicial no capacitor (Volts)

# Condições iniciais
I0 = 0  # Corrente inicial (A)

# Sistema de EDOs
def rlc_series(t, y):
    I, V_C = y
    dI_dt = (-R * I - V_C / C) / L
    dV_C_dt = I
    return [dI_dt, dV_C_dt]

# Intervalo de tempo para simulação
t_span = (0, 20)  # Simular até 20s para garantir tempo de resposta
t_eval = np.linspace(0, 20, 10000)

# Resolver a EDO
sol = solve_ivp(rlc_series, t_span, [I0, V_C0], t_eval=t_eval, method='RK45')

# Encontrar o tempo onde a corrente é aproximadamente zero
idx = np.where(np.abs(sol.y[0]) <= 0.0005)[0]
t_zero = sol.t[idx[0]] if len(idx) > 0 else None
V_C_zero = sol.y[1, idx[0]] if len(idx) > 0 else None

print(f"(a) Tempo em que a corrente zera: {t_zero:.6f} s")
print(f"(b) Tensão no capacitor nesse tempo: {V_C_zero:.6f} V")

# Plotando os resultados
plt.figure(figsize=(10, 5))
plt.plot(sol.t, sol.y[0], label='Corrente I(t)', color='b')
plt.plot(sol.t, sol.y[1], label='Tensão no Capacitor V_C(t)', color='r')
plt.axvline(t_zero, color='g', linestyle='--', label=f't_zero = {t_zero:.6f} s')
plt.xlabel('Tempo (s)')
plt.ylabel('Corrente (A) / Tensão (V)')
plt.title('Evolução da corrente e tensão no capacitor')
plt.legend()
plt.grid()
plt.show()
import numpy as np
import matplotlib.pyplot as plt

# Dados fornecidos
t = np.array([0, 0.5, 1, 2, 3])  # Tempo em segundos
V = np.array([100, 50, 35, 9.5, 0.05])  # Tensão em volts
C = 10e-3  # Capacitância em farads (10mF)

# Cálculo da derivada numérica usando métodos numéricos de derivação
from scipy.interpolate import CubicSpline

# Interpolação cúbica para suavizar a derivação
cs = CubicSpline(t, V)
dVdt = cs.derivative()(t)

# A corrente é Ic = C * (dV/dt)
Ic = C * dVdt

# Plotando os resultados
plt.figure(figsize=(8, 5))
plt.plot(t, Ic, marker='o', linestyle='-', label='Corrente Ic(t)')
plt.plot(t, V, marker='s', linestyle='--', label='Tensão V(t)')
plt.xlabel('Tempo (s)')
plt.ylabel('Corrente (A) / Tensão (V)')
plt.title('Corrente estimada e Tensão medida em função do tempo')
plt.legend()
plt.grid()
plt.show()

# Exibir os valores calculados
tabela = np.column_stack((t, Ic))
print("Tempo (s) | Corrente (A)")
print("------------------------")
for linha in tabela:
    print(f"{linha[0]:.2f}       | {linha[1]:.4f}")


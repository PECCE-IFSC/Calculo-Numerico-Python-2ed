import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import simps

# Dados fornecidos
t = np.array([0, 0.50, 1.00, 1.50, 2.00, 2.50, 3.00])  # Tempo (s)
V = np.array([10, 6.10, 3.70, 2.25, 1.42, 0.78, 0.50])  # Tensão (V)
I = np.array([10, 6.05, 3.65, 2.25, 1.40, 0.80, 0.50])  # Corrente (A)
P = V * I  # Potência instantânea (W)

# Intervalo desejado [1, 2] segundos
mask = (t >= 1) & (t <= 2)
t_selected = t[mask]
P_selected = P[mask]

# Cálculo da potência média usando integração numérica
P_media = simps(P_selected, t_selected) / (t_selected[-1] - t_selected[0])

# Plotando a potência instantânea
plt.plot(t, P, marker='o', label='Potência Instantânea (W)', color='red')
plt.xlabel("Tempo (s)")
plt.ylabel("Potência (W)")
plt.title("Potência Instantânea ao Longo do Tempo")
plt.legend()
plt.grid()
plt.show()

# Exibindo a potência média
print(f"A potência média no intervalo [1,2]s é {P_media:.2f} W")

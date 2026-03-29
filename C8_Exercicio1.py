import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import simps

# Parâmetros da onda
f = 60  # Frequência em Hz
w = 2 * np.pi * f  # Frequência angular em rad/s
A = 311  # Amplitude máxima

# Vetor de tempo para um ciclo completo
T = np.linspace(0, 1/f, 1000)

# Criando a onda senoidal
theta = w * T
onda_original = A * np.sin(theta)

# Aplicando transformações
onda_modificada = np.abs(onda_original)  # Rebate a parte negativa

# Zerar valores conforme condições
onda_modificada[(theta % (2*np.pi) < np.pi/12) | ((theta % (2*np.pi) > np.pi) & (theta % (2*np.pi) < np.pi + np.pi/12))] = 0

# Cálculo do valor eficaz usando integração numérica
onda_quadrada = onda_modificada ** 2
valor_eficaz = np.sqrt(simps(onda_quadrada, T) / (1/f))

# Plotando a onda
plt.plot(T, onda_modificada, label='Onda Modificada', color='blue')
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.title("Onda Modificada com 60Hz")
plt.legend()
plt.grid()
plt.show()

# Exibindo o valor eficaz
print(f"O valor eficaz da onda modificada é {valor_eficaz:.2f} V")

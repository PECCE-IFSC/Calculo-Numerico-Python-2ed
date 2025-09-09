import numpy as np
import matplotlib.pyplot as plt

# Parâmetros da onda
f = 60  # Frequência em Hz
w = 2 * np.pi * f  # Frequência angular em rad/s
A = 311  # Amplitude máxima

# Vetor de tempo
T = np.linspace(0, 1/30, 1000)  # Duas repetições do ciclo

# Criando a onda senoidal
theta = w * T
onda_original = A * np.sin(theta)

# Aplicando transformações
onda_modificada = np.abs(onda_original)  # Rebate a parte negativa

# Zerar valores conforme condições
onda_modificada[(theta % (2*np.pi) < np.pi/12) | ((theta % (2*np.pi) > np.pi) & (theta % (2*np.pi) < np.pi + np.pi/12))] = 0

# Plotando a onda
plt.plot(T, onda_modificada, label='Onda Modificada', color='blue')
plt.xlabel("Tempo (s)")
plt.ylabel("Amplitude")
plt.title("Onda Modificada com 60Hz")
plt.legend()
plt.grid()
plt.show()
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Dados fornecidos
t = np.array([0, 5, 10, 15, 20, 25, 30])  # tempo (s)
c = np.array([2.24, 1.85, 1.42, 1.02, 0.86, 0.74, 0.58])  # concentração

# Derivada numérica de c em relação a t usando diferenças centrais
dc_dt = np.zeros_like(c)
dc_dt[0] = (c[1] - c[0]) / (t[1] - t[0])  # Diferença progressiva para o primeiro ponto
dc_dt[-1] = (c[-1] - c[-2]) / (t[-1] - t[-2])  # Diferença regressiva para o último ponto

# Diferença central para os pontos intermediários
for i in range(1, len(c)-1):
    dc_dt[i] = (c[i+1] - c[i-1]) / (t[i+1] - t[i-1])

# Eliminar valores onde dc/dt é positivo (para evitar log de número negativo)
valid_idx = dc_dt < 0
log_c = np.log(c[valid_idx])
log_neg_dc_dt = np.log(-dc_dt[valid_idx])

# Regressão linear: log(-dc/dt) = log(k) + n*log(c)
slope, intercept, r_value, p_value, std_err = linregress(log_c, log_neg_dc_dt)
n = slope
log_k = intercept
k = np.exp(log_k)

# Resultados
print(f"Ordem da reação (n): {n:.4f}")
print(f"Constante de velocidade (k): {k:.6f} 1/s")

# Plot (opcional)
plt.scatter(log_c, log_neg_dc_dt, label='Dados')
plt.plot(log_c, slope * log_c + intercept, color='red', label='Ajuste linear')
plt.xlabel('log(c)')
plt.ylabel('log(-dc/dt)')
plt.title('Regressão linear para determinar n e k')
plt.legend()
plt.grid(True)
plt.show()

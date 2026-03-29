import numpy as np
import pandas as pd

# Dados fornecidos
t = np.array([0, 30, 60, 90, 120, 150])  # tempo em segundos
y = np.array([0, 38, 62, 84, 105, 122])   # distância em km

# Converter km para metros para ter velocidade e aceleração no SI
y_m = y * 1000  # metros

# Derivadas numéricas usando diferenças centrais e progressivas/regressivas nas extremidades
# Velocidade (primeira derivada)
v = np.zeros_like(y_m, dtype=float)
for i in range(len(t)):
    if i == 0:
        v[i] = (y_m[i+1] - y_m[i]) / (t[i+1] - t[i])  # forward difference
    elif i == len(t) - 1:
        v[i] = (y_m[i] - y_m[i-1]) / (t[i] - t[i-1])  # backward difference
    else:
        v[i] = (y_m[i+1] - y_m[i-1]) / (t[i+1] - t[i-1])  # central difference

# Aceleração (segunda derivada)
a = np.zeros_like(y_m, dtype=float)
for i in range(len(t)):
    if i == 0 or i == len(t) - 1:
        a[i] = np.nan  # não pode calcular aceleração nas extremidades com central diff
    else:
        a[i] = (y_m[i+1] - 2*y_m[i] + y_m[i-1]) / ((t[i+1] - t[i])**2)

# Montar os resultados em uma tabela
df = pd.DataFrame({
    't (s)': t,
    'y (km)': y,
    'v (m/s)': np.round(v, 2),
    'a (m/s²)': np.round(a, 2)
})

df
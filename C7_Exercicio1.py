import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Dados da tabela
R = np.array([1, 1.1, 1.25, 1.5, 2, 2.2, 3.5, 5, 6, 6.5, 7, 8, 8.75, 9.5, 10])
I = np.array([10, 9, 8.9, 7, 6, 5.5, 4, 2, 1.5, 1.1, 1.05, 1, 1, 1.1, 0.95])

# Definição do modelo de ajuste (exponencial)
def model(R, a, b):
    return a * np.exp(b * R)

# Ajuste da curva
params, covariance = curve_fit(model, R, I, p0=(10, -0.1))

# Geração de valores ajustados
R_fit = np.linspace(min(R), max(R), 100)
I_fit = model(R_fit, *params)

# Plotando os dados originais e a curva ajustada
plt.scatter(R, I, label="Dados experimentais", color="red")
plt.plot(R_fit, I_fit, label=f"Ajuste: {params[0]:.2f} * exp({params[1]:.2f} * R)", color="blue")
plt.xlabel("Resistência (Ω)")
plt.ylabel("Corrente (A)")
plt.title("Ajuste de Curva para Medições de Aterramento")
plt.legend()
plt.grid()
plt.show()

# Exibindo parâmetros ajustados
print(f"Parâmetros ajustados: a = {params[0]:.4f}, b = {params[1]:.4f}")
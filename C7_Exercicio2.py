import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# Dados fornecidos
H = np.array([-50, -5, 5, 75])  # Campo magnético (A/m)
B = np.array([-300, -50, 180, 350])  # Indução magnética (mT)

# Ajuste de curva usando spline cúbico
spline = interp1d(H, B, kind='cubic')

# Encontrando B para H = 0
B_0 = spline(0)

# Gerando valores para plotagem
H_fit = np.linspace(min(H), max(H), 100)
B_fit = spline(H_fit)

# Plotando os dados e a curva ajustada
plt.scatter(H, B, color='red', label='Dados experimentais')
plt.plot(H_fit, B_fit, color='blue', label='Ajuste spline cúbico')
plt.axvline(0, color='green', linestyle='--', label='H = 0 A/m')
plt.axhline(B_0, color='purple', linestyle='--', label=f'B(0) = {B_0:.2f} mT')
plt.xlabel("H (A/m)")
plt.ylabel("B (mT)")
plt.title("Curva de Saturação Magnética (B × H)")
plt.legend()
plt.grid()
plt.show()

# Exibindo o valor interpolado
print(f"O valor da indução magnética para H = 0 A/m é B = {B_0:.2f} mT")
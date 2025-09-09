import numpy as np
import matplotlib.pyplot as plt

# Dados fornecidos
T = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])  # Tempo (s)
H = np.array([80, -60, 40, -30, 20, -10, 5, -2.5, 1.25, -0.625, 0.3125])  # Campo magnético (A/m)

# Ajuste polinomial (grau 4 para um bom compromisso entre precisão e simplicidade)
p = np.polyfit(T, H, 4)
polynomial = np.poly1d(p)

# Gerando valores ajustados
T_fit = np.linspace(min(T), max(T), 100)
H_fit = polynomial(T_fit)

# Plotando os dados e a curva ajustada
plt.scatter(T, H, color='red', label='Dados experimentais')
plt.plot(T_fit, H_fit, color='blue', label=f'Ajuste polinomial grau 4')
plt.xlabel("Tempo (s)")
plt.ylabel("Campo Magnético H (A/m)")
plt.title("Ajuste Polinomial do Processo de Desmagnetização")
plt.legend()
plt.grid()
plt.show()

# Exibindo o polinômio encontrado
print("Polinômio ajustado:")
print(polynomial)

import numpy as np
import matplotlib.pyplot as plt

# --- Exercício 4 ---

print("--- Exercício 4: Solução Numérica via Runge-Kutta de Quarta Ordem ---")

# Define a função f(x, y) = dy/dx
def f_ex4(x, y):
    return y * x**2 + x + 2 * y

# Condição inicial
x0 = 0.0
y0 = 2.0

# Parâmetros de integração
h = 0.25 # Passo de integração
x_start = 0.0
x_end = 2.0

# Lista para armazenar os resultados
x_values_ex4 = [x0]
y_values_ex4 = [y0]

# Implementação do método de Runge-Kutta de Quarta Ordem (RK4)
x_current = x0
y_current = y0

while x_current < x_end:
    k1 = h * f_ex4(x_current, y_current)
    k2 = h * f_ex4(x_current + h/2, y_current + k1/2)
    k3 = h * f_ex4(x_current + h/2, y_current + k2/2)
    k4 = h * f_ex4(x_current + h, y_current + k3)

    y_next = y_current + (1/6) * (k1 + 2*k2 + 2*k3 + k4)
    x_next = x_current + h

    x_values_ex4.append(x_next)
    y_values_ex4.append(y_next)

    x_current = x_next
    y_current = y_next

print("Resultados Numéricos (RK4):")
for i in range(len(x_values_ex4)):
    print(f"x = {x_values_ex4[i]:.1f}, y = {y_values_ex4[i]:.6f}")

# (Opcional) Comparação com a solução analítica do Exercício 3, se desejado.
# def analytical_solution_ex3(x):
#     return np.exp((x**3 / 3) - (1.1 * x))

# y_analytical_ex4 = [analytical_solution_ex3(x) for x in x_values_ex4]

# Plotar os resultados
plt.figure(figsize=(10, 6))
plt.plot(x_values_ex4, y_values_ex4, 'o-', label='Solução Numérica (RK4)', color='red')
# plt.plot(x_values_ex4, y_analytical_ex4, 'x--', label='Solução Analítica', color='blue') # Se quiser comparar
plt.title('Exercício 4: Solução Numérica (RK4) de dy/dx = yx² - 1.1y')
plt.xlabel('x')
plt.ylabel('y(x)')
plt.grid(True)
plt.legend()
plt.show()
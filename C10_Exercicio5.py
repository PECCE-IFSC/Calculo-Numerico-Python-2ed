import numpy as np
import matplotlib.pyplot as plt

print("\n--- Novo Exercício com novos parâmetros ---")

# --- Parte 1: Solução Analítica ---
def analytical_solution_new(x):
    return np.exp(x**2)

x_analytical = np.linspace(1, 2, 100)
y_analytical = analytical_solution_new(x_analytical)

print("\nValores da Solução Analítica:")
print(f"y(1.0) = {analytical_solution_new(1.0):.6f}")
print(f"y(1.5) = {analytical_solution_new(1.5):.6f}")
print(f"y(2.0) = {analytical_solution_new(2.0):.6f}")

# --- Parte 2: Solução Numérica com RK4 ---
def f_new(x, y):
    return 2 * x * y

x0 = 1.0
y0 = np.exp(1)  # Aproximadamente 2.71828
h = 0.25
x_end = 2.0

x_values = [x0]
y_values = [y0]
x_current = x0
y_current = y0

while x_current < x_end:
    k1 = h * f_new(x_current, y_current)
    k2 = h * f_new(x_current + h/2, y_current + k1/2)
    k3 = h * f_new(x_current + h/2, y_current + k2/2)
    k4 = h * f_new(x_current + h, y_current + k3)

    y_next = y_current + (1/6) * (k1 + 2*k2 + 2*k3 + k4)
    x_next = x_current + h

    x_values.append(x_next)
    y_values.append(y_next)

    x_current = x_next
    y_current = y_next

print("\nResultados Numéricos (RK4):")
for i in range(len(x_values)):
    print(f"x = {x_values[i]:.2f}, y = {y_values[i]:.6f}")

# --- Gráfico ---
plt.figure(figsize=(10, 6))
plt.plot(x_analytical, y_analytical, label='Solução Analítica', color='blue')
plt.plot(x_values, y_values, 'o--', label='Solução Numérica (RK4)', color='red')
plt.title('Solução Analítica vs. Numérica de dy/dx = 2x·y')
plt.xlabel('x')
plt.ylabel('y(x)')
plt.grid(True)
plt.legend()
plt.show()

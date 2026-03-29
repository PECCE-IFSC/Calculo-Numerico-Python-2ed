import numpy as np
import matplotlib.pyplot as plt

# Parâmetros do problema
A0 = 2
T = 0.5
N = 5  # número de termos da série
t = np.linspace(0, T, 1000)

# Série de Fourier
def fourier_term(n, t):
    k = 2*n - 1
    return (2*A0)/(k*np.pi) * np.sin(3*np.pi*k*t/T)

# Plotando cada termo individualmente
plt.figure(figsize=(12, 8))
for n in range(1, N+1):
    fn = fourier_term(n, t)
    plt.plot(t, fn, label=f'Termo {n}')

plt.title('Primeiros 6 termos individuais da série de Fourier')
plt.xlabel('t (s)')
plt.ylabel('f(t)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Soma parcial dos 5 termos
f_sum = np.zeros_like(t)
for n in range(1, N+1):
    f_sum += fourier_term(n, t)

plt.figure(figsize=(10, 5))
plt.plot(t, f_sum, label='Soma dos 5 termos', color='black')
plt.title('Soma dos 5 primeiros termos da série de Fourier')
plt.xlabel('t (s)')
plt.ylabel('f(t)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

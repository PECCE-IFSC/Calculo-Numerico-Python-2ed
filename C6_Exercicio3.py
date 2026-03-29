import numpy as np

def f(x, y):
    return np.array([
        x**2 + x*y - 22,
        y + 2*x*y**2 - 48
    ], dtype=float)

def J(x, y):
    return np.array([
        [2*x + y, x],
        [2*y**2, 1 + 4*x*y]
    ], dtype=float)

x, y = 3, 2
tolerancia = 1e-6
iteracao = 0

while True:
    iteracao += 1
    F = f(x, y)
    J_inv = np.linalg.inv(J(x, y))
    delta = np.dot(J_inv, -F)
    x += delta[0]
    y += delta[1]
    if np.linalg.norm(delta, ord=2) < tolerancia:
        break

print(f"Exercício 3:\nx = {x:.4f}, y = {y:.4f}, iterações = {iteracao}")

def f(x, y):
    return np.array([
        y + x**2 - x - 0.5,
        y + 3*x*y - x**2
    ], dtype=float)

def J(x, y):
    return np.array([
        [2*x - 1, 1],
        [-2*x, 1 + 3*x]
    ], dtype=float)

x, y = 1.0, 0.0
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

print(f"Exercício 5:\nx = {x:.4f}, y = {y:.4f}, iterações = {iteracao}")

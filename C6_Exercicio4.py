def f(x, y):
    return np.array([
        (x - 2)**2 + (y - 2)**2 - 2,
        x**2 + y**2 - 4
    ], dtype=float)

def J(x, y):
    return np.array([
        [2*(x - 2), 2*(y - 2)],
        [2*x, 2*y]
    ], dtype=float)

x, y = 0, 1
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

print(f"Exercício 4:\nx = {x:.4f}, y = {y:.4f}, iterações = {iteracao}")

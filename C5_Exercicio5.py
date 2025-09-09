import numpy as np

A = np.array([
    [0.625, -0.25, -0.05],
    [0.5, -0.25, -0.25],
    [0.425, -0.25, -0.05]
])
b = np.array([0, 5, 0])

V = np.linalg.solve(A, b)

print(f"V1 = {V[0]:.1f} V")
print(f"V2 = {V[1]:.1f} V")
print(f"V3 = {V[2]:.1f} V")

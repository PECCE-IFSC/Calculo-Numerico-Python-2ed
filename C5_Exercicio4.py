import numpy as np

A = np.array([
    [18, -8, -4],
    [-48, 22, -10],
    [-4, -10, 16]
])
b = np.array([30, 0, 0])

I = np.linalg.solve(A, b)

print(f"I1 = {I[0]:.2f} A")
print(f"I2 = {I[1]:.2f} A")
print(f"I3 = {I[2]:.2f} A")

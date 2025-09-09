import numpy as np

# Dados fornecidos
y = np.array([0, 0.004, 0.008, 0.014, 0.020, 0.026])
v = np.array([0, 0.782, 0.998, 2.519, 3.840, 5.009])

# Viscosidade dinâmica do ar
mu = 2e-5   # N·s/m²

# Aproximação da derivada dv/dy na parede (y=0)
# Usamos os DOIS PRIMEIROS PONTOS da tabela, que correspondem a y=0 e y=0.002
dv_dy = (v[1] - v[0]) / (y[1] - y[0])

# Cálculo da tensão de cisalhamento
tau = mu * dv_dy

# Resultado
print(f"dv/dy ≈ {dv_dy:.4f} s⁻¹")
print(f"Tensão de cisalhamento τ ≈ {tau:.6e} N/m²")
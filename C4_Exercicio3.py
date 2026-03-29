import numpy as np

# Constantes fornecidas
IS = 1.10e-15  # Corrente de saturação (A)
VT = 25.10e-3  # Tensão térmica (V)
IC = 908.5538e-6  # Corrente de coletor (A)

# Cálculo da tensão VBE
VBE = VT * np.log(IC / IS + 1)

# Resultado
print("Exercício 3 - Ponto de operação do TBJ:")
print(f"VBE = {VBE:.3f} V")
print(f"IC = {IC * 1e6:.4f} µA")

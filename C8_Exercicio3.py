import numpy as np

# Dados da tabela
x = np.array([0, 3, 6, 9, 12, 15, 18, 21, 24])
H = np.array([0, 2.2, 3.1, 2.9, 2.5, 2.8, 2.1, 1.5, 0])

# Aplicando a regra do trapézio composta
area = np.trapz(H, x)
area

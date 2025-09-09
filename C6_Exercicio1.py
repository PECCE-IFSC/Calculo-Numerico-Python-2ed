import numpy as np
from scipy.optimize import fsolve

# Definição dos parâmetros
Icr = 31.9824e-9  # Corrente de saturação reversa (A)
n = 2            # Fator de idealidade
temp = 300       # Temperatura (K)
k = 1.3806e-23   # Constante de Boltzmann (J/K)
q = 1.6022e-19   # Carga do elétron (C)
V = 5            # Tensão de alimentação (V)
R = 2            # Resistência ajustada (ohms)

# Funções não lineares
def equations(vars):
    Id, Vd = vars
    eq1 = Icr * (np.exp(Vd / (n * (k * temp / q))) - 1) - Id
    eq2 = (V - Vd) / R - Id
    return [eq1, eq2]

# Chute inicial
initial_guess = [1,2]

# Resolvendo o sistema
solution = fsolve(equations, initial_guess)
Id_sol, Vd_sol = solution

# Exibindo a solução
print("Solução do sistema:")
print(f"Id = {Id_sol:.6f} A")
print(f"Vd = {Vd_sol:.6f} V")

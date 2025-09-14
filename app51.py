import numpy as np  # type: ignore # Importa a biblioteca numpy

# Função que calcula as raízes de uma equação do segundo grau
def calcular_raizes(a, b, c):
    # calcular_raizes(a, b, c): Calcula as raízes de uma equação do segundo grau
    coeficientes = [a, b, c]
    
    # Usando numpy.roots para calcular as raízes
    raizes = np.roots(coeficientes)  # Função interna do numpy para calcular as raízes de uma equação do segundo grau
    return raizes

# Solicitando os coeficientes ao usuário
a = float(input("Digite o coeficiente a: "))
b = float(input("Digite o coeficiente b: "))            
c = float(input("Digite o coeficiente c: "))

# Calculando as raízes
raizes = calcular_raizes(a, b, c)       

# Imprimindo os resultados
print(f"As raízes da equação são: {raizes[0]} e {raizes[1]}")
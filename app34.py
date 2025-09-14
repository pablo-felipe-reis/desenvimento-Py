#Parâmetros, procedimentos e funções
def taximetro(distancia , bandeira=1):   # Valor= 1 é o valor padrão do multiplicador  
    
    largada = 3
    km_rodado = 2
    valor = (largada + distancia *
             km_rodado) * bandeira
    return valor 

pagamento = taximetro (3.5)
print(pagamento)

       
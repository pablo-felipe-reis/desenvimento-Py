#Parâmetros, procedimentos e funções

def calcula_imc (peso, altura):
    
    return peso * 100/ (altura *2) 

peso = eval(input ('digite o peso em quilos'))   #Imput devolve texto, eval número inteiro

altura =eval(input ('Digite a altura em centímetros'))

imc = calcula_imc (peso, altura)

print('imc =', imc) 
 


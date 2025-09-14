#SOMA DE DUAS VARIAVÉIS, USO DE CONDICIONAIS IF E ELSE 

#variavél é um objeto ,É UM POUCO MAIS QUE UMA VARIÁVEL. 
A= int(input('Digite o valor de A:'))    #Função para digitar o valor ou string da variavél  INPUT 
B= int(input('Digite o valor de B:'))
C= int (input('Digite o valor de C'))

soma= A + B    #FUNÇÃO PARA SOMAR AS VARIAVÉIS A E B
print(f"imprima o valor da soma de A e B: é {soma}")  #IMPRIMIR NA TELA O VALOR DE A E B{SOMA}

if soma < C:  #SE O RESULTADO FOR MENOR ,ENCERRA AQUI
   print ('A soma é menor que C')
else:    #SE NÃO AQUI.
   print ('A soma não é menor que C')

#AQUI É O FIM DO CÓDIGO
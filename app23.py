#Estrutura FOR exemplo 

numeros = [1, 2, 3, 4, 5]       
for numero in numeros:                   
    quadrado = numero ** 2
    print(f'O quadrado de {numero} é {quadrado}')
    
'''   Exemplo de Comentário de trecho , e também a Explicação da execução do Código acima.

   1.  A linha 3 define uma lista de números chamada numeros .
   
   2. A linha 4 mostra a criação do laço, com a variável numero percorrendo cada elemento na lista numeros .
   
   3. A linha 5 calcula o quadrado do número atual.
   
   4. A linha 6 imprime o número e seu quadrado.
'''
'''
for item in range(5):  #Outro valor de sequencial , ele define um espaço de valores 
    print(item)         #o range sempre termnina com 1 menor 
    
    for item in range (20, 25):
        print(item)
        
        
    for item in range (100,150,10):
        print(item)
'''        
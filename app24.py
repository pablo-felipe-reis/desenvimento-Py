'''
for num in range(1, 11):
    if num == 5:
        continue #Faz com que ele pule o loop do momento  
        break
    else:
        print(num)
print('Laço encerrado')
'''


'''
1. Quando o número atual é 5, a instrução break é executada, encerrando o laço for imediatamente.

2. Isso significa que os números após 5 não serão impressos.
'''

"""
Analisando linha a linha do código, observamos que:

1.A linha 1 cria um laço for que itera sobre a sequência de números de 1 a 10.
2.A linha 2 verifica se o número atual é 5.
3.Se o número atual for 5, a instrução continue é executada, pulando o restante do bloco do laço e iniciando a próxima iteração.
4.Caso contrário, a linha 5 imprime o número atual.
5.Após o laço terminar, a linha 6 imprime a mensagem "Laço encerrado".
"""

#Exemplo com continue
#Vejamos um exemplo no qual imprimimos todos os números inteiros de 1 a 10, pulando apenas o número 5.

#Segundo Exemplo 

for num in range(1, 11):
    
    if num % 2 == 0:  #(VAI VERIFICAR SE O RESTO DA DIVISÃO,  POR DOIS É IGUAL A 0, OU SEJA SE O NUMERO FOR PAR)
       
        pass  #PASSE DIRETO
    
    else:  
        
     print(num)
 
print('Laço encerrado')       
 
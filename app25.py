'''       
print ("antes while")
palavra = input("Entre com uma palavra:")
while palavra != "sair":
   print ("dentro do while")
   palavra = input("Digite sair para encerrar o laço:")
print("Você digitou sair e agora está fora do laço")
'''
# EXEMPLO DE wHILE 

'''
while True:
    print('loop')
    palavra = input('Entre com uma palavra:')
    if palavra == 'sair':
        break
    print('Você digitou sair e agora está fora do laço')
 '''

#Exemplo de While com if, break para sair de Loop 

while True: #EXEMPLO DE LAÇO ANINHADO
    print('Você está no primeiro laço.')
    opcao1 = input('Deseja sair dele? Digite Sim para isso \n')
    if opcao1 == 'Sim':
        break # este break é do primeiro laço 
    else:
        while True:
            print ('Você está no segundo laço.')
            opcao2 = input('Deseja sair dele? Digite Sim para isso. \n')
            break # Este break é do segundo laço 
        print('Você saiu do segundo laço.')
        


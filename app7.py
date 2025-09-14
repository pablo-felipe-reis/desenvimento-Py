#INFORMAÇÕES PARA DIGITAR NA TELA 
print('--'*30)
print('Bem vindo ao meu programa!')
nome =  input('Qual é o seu nome?') 
print('--'*30)#'pablo'       #toda variavél é um objeto ,É UM POUCO MAIS QUE UMA VARIÁVEL. 
idade = input('Qual é a sua idade?')  
print('--'*30)#29
peso  = input('Qual o seu peso?')                     #80,2          
print('--'*30)
endereco = input('Qual é o seu endereço?')
print('--'*30)
escolaridade = input('Qual é o seu nível de escolaridade?')
print('--'*30)
faculdade = input('Você está na faculdade? (Sim/Não)')
if faculdade.lower() == 'sim':
    curso = input('Qual é o seu curso?')
    print('--'*30)
    print('Ótimo! Você está estudando {}.'.format(curso))
profissao = input('Qual é a sua profissão?')
print('--'*30)
print('Obrigado por compartilhar suas informações!')
print('Você mora em {}, tem {} anos, pesa {} kg, é  estudou {} faculdade {} e trabalha como {}.'.format(endereco, idade, peso, escolaridade,faculdade, profissao))
print('Obrigado por responder!')

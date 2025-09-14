#Criando um dicionário com alguns pares Chave-valor
dicionario ={
  "nome": "Pablo",
  "idade": '29',
  "cidade": "Rio de Janeiro" 
}

#Acessando e imprimendi valores individuais usando chaves 
nome = dicionario ['nome']
idade = dicionario ['idade']
cidade = dicionario ['cidade']

print(f'nome:{nome}')
print(f'idade:{idade}')
print(f'cidade:{cidade}')

#Adcionando um par chave-valor ao  dicinário

dicionario ['profissão'] = "babá e Programador"
print(f'dicionário após adicionar profissão:{dicionario}')

#Modificando o valor associado a uma chave existente

dicionario ['idade'] = 30
print(f'dicionário após modificar a idade:{dicionario}') 

#Removendo um par chave-valor do dicionário 

del dicionario ['cidade']
print(f'dicionario após remover a cidade:{dicionario}')

# Acessando todas as chaves e valores do dicionario 

chaves = dicionario.keys()
valores = dicionario.values()

print(f'chaves: {list(chaves)}')
print(f'valores: {list(valores)}')

#Iterando sobre os pares chave-valor do dicionário

print('interando sobre o dicionário:')
  
for  chave, valor in dicionario.items():
    print(f'{chave}: {valor}')
    
#Verificando se uma chave existe no dicionário

if "nome" in dicionario:
    print(f'o nome no dicionário é {dicionario["nome"]}')
else:
    print ( 'A chave "nome" não está no dicionário')
    
    
#Usando o método get() para acessar valores de forma segura 

profissao = dicionario.get('profissão', 'desconhecido')
print(f'Profissão:{profissao}')

#Limpando todos os elementos do dicionário 

dicionario.clear()
print(f'Dicionário após limpar todos os elementos:{dicionario}')

    

    
    
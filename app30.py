#Tuplas 

tuplas_heterogenea = ( 1, "olá", 3.14 , [10,20,30], {"chave": "valor"})

#Acessando e imprimindo elentos individuais da tupla

print(f'Inteiro:{tuplas_heterogenea[0]}')
print(f'String:{tuplas_heterogenea[1]}')
print(f'Float:{tuplas_heterogenea[2]}')
print(f'Lista:{tuplas_heterogenea[3]}')
print(f'Dicionário:{tuplas_heterogenea[4]}')

#Modificando a Lista dentro da Tupla 
tuplas_heterogenea[3].append(40)
print(f'Lista modificada: {tuplas_heterogenea}[3]')

#Acessando um valor no dicionário dentro da tupla
valor_dict = tuplas_heterogenea[4] ["chave"]
print(f'valor no dicionário:{valor_dict}')

#Iterando sobre a  tupla e imprimendo os tipos de cada elemento 

for elemento in tuplas_heterogenea:
    print(f'Elemento {elemento} , Tipo: {type(elemento)}')

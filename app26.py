#EXEMPLO DE LISTA /VETORES 

#Criando uma lista com alguns elementos

lista = [10, 20, 30, 40, 50]

#Acessando elementos individuais da lista
primeiro_elemento = lista[0]
segundo_elemento  =  lista[1]

#Imprimindo os elementos acessados

print(f'O primeiro elemento da lista é {primeiro_elemento}')
print(f'O segundo elemento da lista é {segundo_elemento}\n')

#Adcionando um elemento ao final da Lista

lista.append (60)
print(f'Lista após adcionar 60:{lista}\n')

#Inserindo um elemento  em uma posição específica 

lista.insert(  2,  25) 
print(f'Lista após inserir 25 na posição 2:{lista}\n')

#Removendo o último da Lista

lista.remove (40) #Remove o primeiro valor 40 encontrado
print(f'Lista após remover 40:{lista}\n')

#Removendo o último elemento da Lista

ultimo_elemento = lista.pop()
print(f'Elemento removido:{ultimo_elemento}')
print(f'Lista após remover o último elemento: {lista}\n')

#Acessando um subgrupo da Lista (fatiamento)

sub_lista = lista [1:4]
print (f'Sub-Lista (elementos de índice 1 a 3):{sub_lista}\n')

#Ordenando a Lista
 
lista.sort()
print(f'Lista ordenada:{lista}\n')

#Iterando sobre os elementos da Lista
print(f'Iterando sobre a lista:')

for elemento in lista:
     print(elemento) 
     


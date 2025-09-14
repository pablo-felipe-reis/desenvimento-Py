#Crie um algoritmo que leia um número e mostre o seu dobro, triplo e raiz quadrada.

n= int(input("digite um numéro:"))

d= n *2
t= n *3
r= n ** (1/2)

print("O dobro de {} vale {}.".format (n ,d))
print("O triplo de {} vale {}. A raiz quadrada de {} é igual a {}. ".format(n, t, n, r ))


#Também pode ser feito desta maneira

#n=int(input('digite um número:'))
#print('O dobro de {} vale {}.'.format(n, (n*2)))
#print('O triplo de {} vale {}. A raiz quadrada de {} é igual a {:.2f}.'.format(n, (n*3), n, (n**(1/2))))
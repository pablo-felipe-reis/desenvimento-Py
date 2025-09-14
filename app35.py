#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre qauntos Doláres ela pode comprar.
#Considere U$$ 1.00= R$ 3.27

real= float(input('Quanto dinheiro você tem na carteira?'))
dolar= real / 3.27
print('com R$ {} você pode comprar Us${}'.format(real ,dolar))
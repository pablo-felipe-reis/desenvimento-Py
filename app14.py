#Faça um programa que leia algo pelo teclado é  mostre na tela o seu tipo primitivo e todas as suas informações possíveis sobre ele.
a = input("Digite algo:") #a função input , se não for declarado antes , se é int ou Flout , bool, Doble,  ele sempre devolve STRING , str

print("O tipo primitivo desse valor é", type (a)) 

print("Só tem espaços?",a.isspace())

print("É um numero?",a.isnumeric())

print("É alfabético", a.isalpha())

print("É alfanumérico?",a.isalnum())

print("Está em maiúscula?",a.isupper())

print("Está em minúsculo?",a.islower())

print("Está capitalizada?",a.istitle())  








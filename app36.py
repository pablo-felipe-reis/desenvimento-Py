

def func1(x):   #função com parâmetro            

    x = 10   #variavél local
    print(f'Função func1 - x = {x}')
#não retorna nada, poia não tem return

def func2(x):
    x = 20    #variavél global
    print(f'Função func2 - x = {x}')
    
    return x

vn=0

print(f'Programa principal - vn = {vn}')
vn= func1(vn)
print(f'Programa principal - vn = {vn}')
vn= func2(vn)
print(f'Programa principal - x = {vn}')

 



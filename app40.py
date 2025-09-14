#função fatorial  ex 5! = 5*4*3*2*1 = 120 (COMEÇA DE 5, VAI 4 X 3 X 2 X 1 = 120)
def fatorial(n):
    if n ==0 or n==1: # SE O N FOR IGUAL A 0 OU 1 RETORNA 1
        return 1
    else:
        return n*fatorial(n-1) # RETORNA N VEZES O FATORIAL DE N-1
    
# Testando a função
vfat = fatorial(5) # 5*4*3*2*1 = 120

print(f'resultado recursiva: {vfat}')

#fUNÇÃO NÃO RECURSIVA


def fatorial(n): #
    fat = 1
    if n==0  or n ==1: 
        return fat 
    else:
        for x in range (2,n+1):
            fat = fat*x                                                                    
        return fat  
 
# Testando a função
vfat = fatorial(5)
print(f'resultado iterativa: {vfat}')
 
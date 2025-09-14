#Exemplo For , estrutrura de repetição string
texto = "programação"   #Variável a ser verificada
letra_para_contar = "a" # letra da lista do for 
contador = 0 

for letra in texto:
    if letra == letra_para_contar:
        contador += 1

print(f"A letra '{letra_para_contar}' aparece {contador} vezes na palavra '{texto}'.")


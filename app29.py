#Criando uma string 
texto = "olá,mundo!"

# Acessando caracteres individuais 
primeiro_caractere = texto [0]
ultimo_caractere = texto [-1]
 
print(f"Primeiro caractere:{primeiro_caractere}\n")
print(f"Ultimo caractere:{ultimo_caractere}\n")

#Fatiando uma string 

sub_texto = texto [5:10]
print(f'Substring (Índice 5 a 9):{sub_texto}\n')

#Concatenando strings

saudacao = "Olá"
nome = "Pablo"
frase = saudacao + "," + nome + "!"
print(f"frase concatenada: {frase}\n")

#Dividindo uma string em uma lista

lista_palavras = texto.split()
print(f"lista de palavras: {lista_palavras}\n")

# Substituaindo partes de uma string
texto_modificado = texto.replace ("Mundo" , "Python")
print(f"texto modificado: {texto_modificado}\n")

#Convertendo para maiúscula e minúsculas

texto_maiusculo = texto.upper()
texto_minusculo = texto.lower()

print(f"Texto em maiúsculas: {texto_maiusculo}\n")
print(f"Texto em minúsculas: {texto_minusculo}\n")

#Removendo espaços em branco (trim)

texto_sem_espacos = "    Olá,mundo!    "
texto_sem_espacos = texto_sem_espacos.strip()
print(f'texto sem espaços extra: "{texto_sem_espacos}"\n')

#Verificando a PRESENÇA DE SUBSTRING

if "mundo" in texto:
    print('A palavra "mundo" está presente no texto.')
    
#Formatação de string 

idade = 30
cidade = "Rio de Janeiro"
frase_formatada = f"Meu nome é {nome}  , tenho {idade} anos e moro em {cidade}."
print(f"Frase formatada: {frase_formatada}\n")

#Outro método de formatação 

frase_formatada_2 = "Meu nome é {}, tenho {} anos e moro em {}.".format(nome , idade, cidade)
print(f"Outra frase formatada:{frase_formatada_2}\n")
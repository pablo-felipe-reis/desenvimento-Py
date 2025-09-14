#criando uma calculadora de soma com tkinter
# Importando o módulo tkinter


import tkinter as tk # Importando o módulo tkinter
from tkinter import messagebox # Importando o módulo messagebox

def somar_numeros():
    num1 = float(entry_num1.get())  # Obtendo o valor do primeiro número
    num2 = float(entry_num2.get()) # Obtendo o valor do segundo número
    resultado = num1 + num2  # Somando os números
    messagebox.showinfo("Resultado", f"A soma dos números é: {resultado}")  # Exibindo o resultado

# Criando a janela
janela = tk.Tk()  # Instanciando a classe Tk
janela.title("Calculadora de Soma") # Definindo o título da janela

# Criando os widgets
label_num1 = tk.Label(janela, text="Número 1:")     # Criando um label
label_num1.grid(row=0, column=0, padx=10, pady=5, sticky="e")   # Posicionando o label na janela

entry_num1 = tk.Entry(janela)    # Criando um campo de entrada
entry_num1.grid(row=0, column=1, padx=10, pady=5)           # Posicionando o campo de entrada na janela

label_num2 = tk.Label(janela, text="Número 2:")         # Criando um label
label_num2.grid(row=1, column=0, padx=10, pady=5, sticky="e")  # Posicionando o label na janela

entry_num2 = tk.Entry(janela)           # Criando um campo de entrada
entry_num2.grid(row=1, column=1, padx=10, pady=5)   # Posicionando o campo de entrada na janela

botao_somar = tk.Button(janela, text="Somar", command=somar_numeros)    # Criando um botão
# O parâmetro command recebe a função que será executada ao clicar no botão
botao_somar.grid(row=2, columnspan=2, padx=10, pady=5)  # Posicionando o botão na janela

# Rodando o loop principal
janela.mainloop()  # Executando a janela      
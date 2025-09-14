import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
entry_num1 = tk.Entry(root)
entry_num2 = tk.Entry(root)
entry_num1.pack()
entry_num2.pack()

def div_numeros():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = num1 / num2
        messagebox.showinfo("Resultado", f"O quociente é: {resultado}")
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira número válido.")
    except ZeroDivisionError:
        messagebox.showerror("Erro", "Divisão por zero não é permitida.")

btn = tk.Button(root, text="Dividir", command=div_numeros)
btn.pack()

root.mainloop()
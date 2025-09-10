import tkinter as tk
from tkinter import messagebox

# Função recursiva para soma até N
def soma_recursiva(n):
    if n <= 1:
        return n
    else:
        return n + soma_recursiva(n - 1)


def calcular_soma():
    entrada = entry_numero.get()
    try:
        n = int(entrada)
        if n < 0:
            messagebox.showerror("Erro", "Digite um número inteiro positivo!")
            return
        resultado = soma_recursiva(n)
        label_resultado.config(text=f"Soma de 1 até {n} = {resultado}")
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido!")

# Janela Tkinter
janela = tk.Tk()
janela.title("Soma Recursiva - Tkinter")
janela.geometry("400x200")

label_instrucao = tk.Label(janela, text="Digite um número inteiro positivo:")
label_instrucao.pack(pady=5)

entry_numero = tk.Entry(janela, width=20)
entry_numero.pack(pady=5)

btn_calcular = tk.Button(janela, text="Calcular Soma", command=calcular_soma)
btn_calcular.pack(pady=5)

label_resultado = tk.Label(janela, text="Resultado aparecerá aqui.")
label_resultado.pack(pady=10)

# Loop principal
janela.mainloop()
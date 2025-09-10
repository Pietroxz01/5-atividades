import tkinter as tk
from tkinter import messagebox

# Função Bubble Sort
def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

# Função chamada pelo botão
def ordenar():
    entrada = entry_numeros.get()
    try:
        # Converte para lista de inteiros
        numeros = list(map(int, entrada.split(',')))
        ordenados = bubble_sort(numeros)
        label_resultado.config(text=f"Ordenado: {ordenados}")
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números separados por vírgula!")

# Janela Tkinter
janela = tk.Tk()
janela.title("Bubble Sort - Tkinter")
janela.geometry("400x200")

# Widgets
label_instrucao = tk.Label(janela, text="Digite os números separados por vírgula:")
label_instrucao.pack(pady=5)

entry_numeros = tk.Entry(janela, width=40)
entry_numeros.pack(pady=5)

btn_ordenar = tk.Button(janela, text="Ordenar", command=ordenar)
btn_ordenar.pack(pady=5)

label_resultado = tk.Label(janela, text="Resultado aparecerá aqui.")
label_resultado.pack(pady=10)

# Loop principal
janela.mainloop()

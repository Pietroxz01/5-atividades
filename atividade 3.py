import tkinter as tk
from tkinter import messagebox

# Função de busca linear
def busca_linear(lista, alvo):
    for i, num in enumerate(lista):
        if num == alvo:
            return i  
    return -1


def buscar():
    entrada_lista = entry_lista.get()
    entrada_alvo = entry_alvo.get()
    try:

        lista = list(map(int, entrada_lista.split(',')))
        alvo = int(entrada_alvo)

        pos = busca_linear(lista, alvo)
        if pos != -1:
            label_resultado.config(text=f"Número {alvo} encontrado na posição {pos}.")
        else:
            label_resultado.config(text=f"Número {alvo} NÃO encontrado.")
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números válidos!")

# Janela Tkinter
janela = tk.Tk()
janela.title("Busca Linear - Tkinter")
janela.geometry("420x250")

label_instrucao1 = tk.Label(janela, text="Digite os números separados por vírgula:")
label_instrucao1.pack(pady=5)

entry_lista = tk.Entry(janela, width=40)
entry_lista.pack(pady=5)

label_instrucao2 = tk.Label(janela, text="Digite o número que deseja buscar:")
label_instrucao2.pack(pady=5)

entry_alvo = tk.Entry(janela, width=20)
entry_alvo.pack(pady=5)

btn_buscar = tk.Button(janela, text="Buscar", command=buscar)
btn_buscar.pack(pady=5)

label_resultado = tk.Label(janela, text="Resultado aparecerá aqui.")
label_resultado.pack(pady=10)

janela.mainloop()
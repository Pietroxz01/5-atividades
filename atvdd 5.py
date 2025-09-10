import tkinter as tk

def abrir_cadastro():
    janela_cadastro = tk.Toplevel()
    janela_cadastro.title("Cadastro de Clientes")
    janela_cadastro.geometry("300x200")
    tk.Label(janela_cadastro, text="Tela de Cadastro de Clientes", font=("Arial", 12, "bold")).pack(pady=10)
    tk.Label(janela_cadastro, text="[Aqui ficariam os campos de cadastro]").pack(pady=20)
    tk.Button(janela_cadastro, text="Salvar").pack(pady=5)

def abrir_lista():
    janela_lista = tk.Toplevel()
    janela_lista.title("Lista de Clientes")
    janela_lista.geometry("300x200")
    tk.Label(janela_lista, text="Tela de Lista de Clientes", font=("Arial", 12, "bold")).pack(pady=10)
    tk.Label(janela_lista, text="[Aqui apareceria a lista de clientes cadastrados]").pack(pady=20)

def abrir_busca():
    janela_busca = tk.Toplevel()
    janela_busca.title("Busca de Clientes")
    janela_busca.geometry("300x200")
    tk.Label(janela_busca, text="Tela de Busca de Clientes", font=("Arial", 12, "bold")).pack(pady=10)
    tk.Label(janela_busca, text="[Aqui ficaria o campo para buscar clientes]").pack(pady=20)
    tk.Button(janela_busca, text="Buscar").pack(pady=5)

# Janela principal
janela = tk.Tk()
janela.title("Protótipo - Gerenciador de Clientes")
janela.geometry("400x250")

tk.Label(janela, text="Protótipo de Interface - Clientes", font=("Arial", 14, "bold")).pack(pady=15)

btn_cadastro = tk.Button(janela, text="Cadastro de Clientes", width=25, command=abrir_cadastro)
btn_cadastro.pack(pady=5)

btn_lista = tk.Button(janela, text="Lista de Clientes", width=25, command=abrir_lista)
btn_lista.pack(pady=5)

btn_busca = tk.Button(janela, text="Busca de Clientes", width=25, command=abrir_busca)
btn_busca.pack(pady=5)

janela.mainloop()

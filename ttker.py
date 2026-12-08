import tkinter as tk

janela = tk.Tk()
janela.title("Meu App")
janela.geometry("1900x1080")

# Passo 1: criar o elemento
titulo = tk.Label(text='''1 - Gatilhos
2 - Dias que você ficou sem fazer o vicio 
3 - Diário de responsabilidade 
4 - Seu XP
5 - Adicionar vícios para ser retirados''')

# Passo 2: posicionar na janela
titulo.pack()

subtitulo = tk.Label(text="Bem-vindo!")
subtitulo.pack()


janela.mainloop()
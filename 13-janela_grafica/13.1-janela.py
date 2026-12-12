import tkinter as tk
janela = tk.Tk()
janela.title("Meu primeiro programa gráfico")
janela.geometry("1024x720") #Largura x Altura em pixels


rotulo = tk.Label(janela, text= "Olá, esta é uma janela gráfica.", font= ("Arial", 12))
rotulo.pack(pady=20) #Espaçamento na vertical

rotulo = tk.Label(janela, text= "Complicado", font= ("Arial", 12))
rotulo.pack(pady=40) #Espaçamento na vertical

janela.mainloop()
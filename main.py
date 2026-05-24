import customtkinter as ctk
from controladores.controlador import cadastrar_produto, atualizar_produto, excluir_produto

janela = ctk.CTk()
janela.title("Sistema de Gestão")
janela.geometry("600x400")
janela.maxsize(width=500, height=300)
janela.minsize(width=300, height=200)
ctk.set_default_color_theme("dark-blue")
ctk.set_appearance_mode("dark")

janela.mainloop()
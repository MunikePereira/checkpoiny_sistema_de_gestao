import customtkinter as ctk
from cadastrar import cadastrar
from excluir import excluir
from listar import listar
from atualizar import atualizar
from tkinter import *

def limpar_tela():
    for componente in janela.winfo_children():
        componente.destroy()

    # Janela
janela = ctk.CTk()
janela.title("Sistema de Gestão")
janela.geometry("800x600")
janela.maxsize(width=800, height=600)
janela.minsize(width=300, height=200)
ctk.set_appearance_mode("dark")
def tela_cadastro():
    
    limpar_tela()
    cadastrar(janela)
    Label(janela).pack(pady=10) 
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

def tela_excluir():
    limpar_tela()
    excluir(janela)
    Label(janela).pack(pady=10) 
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

def tela_atualizar():
    limpar_tela()
    atualizar(janela)
    Label(janela).pack(pady=10) 
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

def tela_listar():
    limpar_tela()
    listar(janela)
    Label(janela).pack(pady=10) 
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)


    #cabeçalho  

tela_cbl = ctk.CTkLabel (
    janela,
    text="Bem-vindo ao Sistema De Gestão",
    font=("Arial", 20, "bold"),

)
tela_cbl.pack(pady=20)

def tela_menu():
    limpar_tela()
        # cadastrar do produto

    cadastrar_produto = ctk.CTkButton(
        janela,
        text="Cadastrar Produto",
        font=("arial", 10, "bold"),
        width=250,
        height=40,
        command=tela_cadastro
    )
    cadastrar_produto.pack(pady=20)

        # listar produto

    listar_produto = ctk.CTkButton(
        janela,
        text="Listar Produtos",
        font=("arial", 10, "bold"),
        width=250,
        height=40,
        command=tela_listar
    )
    listar_produto.pack(pady=20)

        # atualizar produto

    atualizar_produto = ctk.CTkButton(
        janela,
        text="Atualizar Produtos",
        font=("arial", 10, "bold"),
        width=250,
        height=40,
        command=tela_atualizar
    )
    atualizar_produto.pack(pady=20)

    # excluir produto

    excluir_produto = ctk.CTkButton(
        janela,
        text="Excluir Produtos",
        font=("arial", 10, "bold"),
        width=250,
        height=40,
        command=tela_excluir
    )
    excluir_produto.pack(pady=20)

tela_menu()
janela.mainloop()
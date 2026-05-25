import customtkinter as ctk
import os
import sys
from datetime import datetime
PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PASTA_RAIZ not in sys.path:
    sys.path.append("C:\\Users\\spere\\OneDrive\\Desktop\\chekpoints\\checkpoiny_sistema_de_gestao")
from banco_dados.banco import listar_produto

janela = ctk.CTk()
janela.title("Sistema de Gestão")
janela.geometry("600x400")
janela.maxsize(width=800, height=400)
janela.minsize(width=300, height=200)
ctk.set_appearance_mode("dark")

lbl_nome = ctk.CTkTextbox(
    janela, 
    font=("Arial", 10, "bold"),
)
lbl_nome.pack(pady=20)



lista = listar_produto()

if lista is None:
    lista = []

if len(lista) > 0:
    for produtos in lista:
        id = produtos[0]
        nome = produtos[1]
        preco = produtos[2]
        quantidade = produtos[3]
        
        data = produtos[4] if len(produtos) > 4 else "Sem data"

        texto_pronto = f"ID: {id} || NOME: {nome} || PREÇO: R$ {preco} || QTD: {quantidade} || DATA: {data}\n"
        lbl_nome.insert("end", texto_pronto)
else:
    lbl_nome.insert("end", "Nenhum produto cadastrado no banco de dados.\n")

janela.mainloop()

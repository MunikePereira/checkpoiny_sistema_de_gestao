import customtkinter as ctk
import os
import sys
PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PASTA_RAIZ not in sys.path:
    sys.path.append("C:\\Users\\spere\\OneDrive\\Desktop\\chekpoints\\checkpoiny_sistema_de_gestao")
from controladores.controlador import excluir_produto

def salvar_dados():
    global id_produto
    id = id_produto.get()
    
    id_produto.delete(0, 'end')

    mensagem = excluir_produto(id)
    print(mensagem)



#cabeçalho
def excluir(janela):
    global id_produto
    tela_cbl = ctk.CTkLabel (
        janela,
        text="Bem-vindo ao Sistema De Gestão",
        font=("Arial", 20, "bold"),

    )
    tela_cbl.pack(pady=20)


        # id produto

    lbl_id= ctk.CTkLabel(
        janela,
        text="ID do Produto:",
        font=("arial", 15, "bold")
    )
    lbl_id.pack(pady=(0, 0), anchor="w", padx=100)
    id_produto = ctk.CTkEntry(
        
        janela,
        placeholder_text="Ex: 123",
        font=("arial", 10, "bold")
    )
    id_produto.pack(pady=(2, 8), anchor="w", padx=100)


    botao = ctk.CTkButton(
        janela,
        text="Excluir!",
        font=("arial", 10, "bold"),
        command=salvar_dados
    )
    botao.pack(pady=20)

import customtkinter as ctk
import os
import sys
PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PASTA_RAIZ not in sys.path:
    sys.path.append("C:\\Users\\spere\\OneDrive\\Desktop\\chekpoints\\checkpoiny_sistema_de_gestao")
from controladores.controlador import processamento_cadastro

def salvar_dados():
    global nome_produto, preco_produto, qtd_produto
    
    nome = nome_produto.get()
    preco = preco_produto.get()
    qtd = qtd_produto.get()

    mensagem = processamento_cadastro(nome, preco, qtd)
    print("RESPOSTA",mensagem)
    
    nome_produto.delete(0, 'end')
    preco_produto.delete(0, 'end')
    qtd_produto.delete(0, 'end')




#cabeçalho
def cadastrar(janela):
    global botao, nome_produto, preco_produto, qtd_produto
    tela_cbl = ctk.CTkLabel (
        janela,
        text="Bem-vindo ao Sistema De Gestão",
        font=("Arial", 20, "bold"),

    )
    tela_cbl.pack(pady=20)


        # nome do produto

    lbl_nome = ctk.CTkLabel(
        janela,
        text="Nome do Produto:",
        font=("arial", 15, "bold")
    )
    lbl_nome.pack(pady=(0, 0), anchor="w", padx=100)
    nome_produto = ctk.CTkEntry(
        
        janela,
        placeholder_text="Ex: Banana",
        font=("arial", 10, "bold")
    )
    nome_produto.pack(pady=(2, 8), anchor="w", padx=100)


        # preço do produto

    lbl_preco = ctk.CTkLabel(
        janela,
        text="Preço do Produto:",
        font=("arial", 15, "bold")
    )
    lbl_preco.pack(pady=(0, 0), anchor="w", padx=100)

    preco_produto = ctk.CTkEntry(
        janela,
        placeholder_text="Ex: 1.99",
        font=("arial", 10, "bold")
    )
    preco_produto.pack(pady=(2, 8), anchor="w", padx=100)


        # quantidade do produto

    lbl_qtd = ctk.CTkLabel(
        janela,
        text="Quantidade: ",
        font=("arial", 15, "bold")
    )
    lbl_qtd.pack(pady=(0, 0), anchor="w", padx=100)

    qtd_produto = ctk.CTkEntry(
        janela,
        placeholder_text="Ex: 2",
        font=("arial", 10, "bold")
    )
    qtd_produto.pack(pady=(2, 8), anchor="w", padx=100)

    botao = ctk.CTkButton(
        janela,
        text="Salvar!",
        font=("arial", 10, "bold"),
        command=salvar_dados
    )
    botao.pack(pady=20)

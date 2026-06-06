import customtkinter as ctk
from banco_dados.banco import listar_produto

def listar(janela):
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


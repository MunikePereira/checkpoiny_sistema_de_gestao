import customtkinter as ctk
from controladores.controlador import cadastrar_produto, atualizar_produto, excluir_produto


def caixa_cadastro(janela, funcao):
    


    botao = ctk.CTkButton(
        janela,
        text="salvar",
        command= funcao
    )
    botao.pack(pady=20)


def iniciar_janela_principal():
    global janela, caixa_nome
    janela = ctk.CTk()
    janela.geometry("400x300") 
    caixa_nome = ctk.CTkEntry(
        janela,
        placeholder_text="Digite o Nome do Produto",
        width=200
    )
    caixa_nome.pack(pady=20)
    caixa_cadastro(janela, lambda:cadastrar_produto())
    janela.mainloop()


iniciar_janela_principal()
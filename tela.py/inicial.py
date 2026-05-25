import customtkinter as ctk
    # Janela
janela = ctk.CTk()
janela.title("Sistema de Gestão")
janela.geometry("600x400")
janela.maxsize(width=800, height=400)
janela.minsize(width=300, height=200)
ctk.set_appearance_mode("dark")

    #cabeçalho  

tela_cbl = ctk.CTkLabel (
    janela,
    text="Bem-vindo ao Sistema De Gestão",
    font=("Arial", 20, "bold"),

)
tela_cbl.pack(pady=20)

    # cadastrar do produto

cadastrar_produto = ctk.CTkButton(
    janela,
    text="Cadastrar Produto",
    font=("arial", 10, "bold"),
    width=250,
    height=40
)
cadastrar_produto.pack(pady=20)

    # listar produto

listar_produto = ctk.CTkButton(
    janela,
    text="Listar Produtos",
    font=("arial", 10, "bold"),
    width=250,
    height=40
)
listar_produto.pack(pady=20)

    # atualizar produto

atualizar_produto = ctk.CTkButton(
    janela,
    text="Atualizar Produtos",
    font=("arial", 10, "bold"),
    width=250,
    height=40
)
atualizar_produto.pack(pady=20)

# excluir produto

excluir_produto = ctk.CTkButton(
    janela,
    text="Excluir Produtos",
    font=("arial", 10, "bold"),
    width=250,
    height=40
)
excluir_produto.pack(pady=20)


janela.mainloop()
# import customtkinter as ctk

# # Função acionada pelo botão para salvar os dados
# def salvar_dados():
#     nome = entry_nome.get()
#     produto = entry_produto.get()
#     quantidade = entry_quantidade.get()
    
#     # Processamento dos dados (aqui você escolhe o destino)
#     print("--- Dados Salvos com Sucesso ---")
#     print(f"Nome do Cliente: {nome}")
#     print(f"Produto: {produto}")
#     print(f"Quantidade: {quantidade}")
#     print("--------------------------------")
    
#     # Opcional: Limpa os campos após salvar
#     entry_nome.delete(0, 'end')
#     entry_produto.delete(0, 'end')
#     entry_quantidade.delete(0, 'end')

# # Configuração da janela principal
# app = ctk.CTk()
# app.title("Cadastro de Produtos")
# app.geometry("400x350")

# # Cabeçalho da interface
# label_titulo = ctk.CTkLabel(app, text="Formulário de Entrada", font=("Arial", 18, "bold"))
# label_titulo.pack(pady=15)

# # Campo: Nome
# label_nome = ctk.CTkLabel(app, text="Nome do Cliente:")
# label_nome.pack(anchor="w", padx=40)
# entry_nome = ctk.CTkEntry(app, placeholder_text="Digite o nome completo", width=320)
# entry_nome.pack(pady=(0, 10))

# # Campo: Produto
# label_produto = ctk.CTkLabel(app, text="Produto:")
# label_produto.pack(anchor="w", padx=40)
# entry_produto = ctk.CTkEntry(app, placeholder_text="Nome do produto", width=320)
# entry_produto.pack(pady=(0, 10))

# # Campo: Quantidade
# label_quantidade = ctk.CTkLabel(app, text="Quantidade:")
# label_quantidade.pack(anchor="w", padx=40)
# entry_quantidade = ctk.CTkEntry(app, placeholder_text="Ex: 5", width=320)
# entry_quantidade.pack(pady=(0, 20))

# # Botão Único para Salvar
# botao_salvar = ctk.CTkButton(app, text="Salvar Informações", command=salvar_dados, fg_color="green", hover_color="darkgreen")
# botao_salvar.pack(pady=10)

# app.mainloop()


from tkinter import *

# --- FUNÇÃO GENÉRICA PARA LIMPAR A TELA ---
def limpar_tela():
    for componente in janela.winfo_children():
        componente.pack_forget()

# --- FUNÇÕES DAS TELAS (CHAMADAS PELOS BOTÕES) ---
def tela_cadastro():
    limpar_tela()
    Label(janela, text="--- TELA DE CADASTRO ---", font=("Arial", 16)).pack(pady=10)
    # Insira aqui os campos de texto (Entry) e botões de salvar
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

def tela_excluir():
    limpar_tela()
    Label(janela, text="--- TELA DE EXCLUSÃO ---", font=("Arial", 16)).pack(pady=10)
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

def tela_atualizar():
    limpar_tela()
    Label(janela, text="--- TELA DE ATUALIZAÇÃO ---", font=("Arial", 16)).pack(pady=10)
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

def tela_listar():
    limpar_tela()
    Label(janela, text="--- LISTAGEM DE ITENS ---", font=("Arial", 16)).pack(pady=10)
    
    Button(janela, text="Voltar ao Menu", command=tela_menu).pack(pady=10)

# --- FUNÇÃO DO MENU PRINCIPAL ---
def tela_menu():
    limpar_tela()
    Label(janela, text="MENU PRINCIPAL", font=("Arial", 18, "bold")).pack(pady=20)
    
    # O segredo está no argumento 'command=' apontando para a função correta
    Button(janela, text="Cadastrar", width=20, command=tela_cadastro).pack(pady=5)
    Button(janela, text="Excluir", width=20, command=tela_excluir).pack(pady=5)
    Button(janela, text="Atualizar", width=20, command=tela_atualizar).pack(pady=5)
    Button(janela, text="Listar", width=20, command=tela_listar).pack(pady=5)

# --- CONFIGURAÇÃO INICIAL DA JANELA ---
janela = Tk()
janela.title("Sistema de Gestão")
janela.geometry("400x400")

# Inicia o programa mostrando o menu
tela_menu()

janela.mainloop()


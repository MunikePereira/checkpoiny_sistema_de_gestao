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
import customtkinter as ctk

# 1. Cria a janela principal do programa
menu = ctk.CTk()
menu.title("Menu Principal")
menu.geometry("400x400") # Define a largura (400) e a altura (400) da janela

# 2. Título do Menu (Texto no topo)
titulo = ctk.CTkLabel(menu, text="Escolha uma Opção", font=("Arial", 22, "bold"))
titulo.pack(pady=30) # O 'pady' serve para dar um espaço em cima e embaixo do texto

# 3. Botão da Opção 1 (Vendas / Cadastro)
botao_vendas = ctk.CTkButton(menu, text="1. Registrar Nova Venda", width=250, height=40)
botao_vendas.pack(pady=15)

# 4. Botão da Opção 2 (Estoque / Produtos)
botao_estoque = ctk.CTkButton(menu, text="2. Consultar Estoque", width=250, height=40)
botao_estoque.pack(pady=15)

# 5. Botão da Opção 3 (Configurações)
botao_config = ctk.CTkButton(menu, text="3. Configurações", width=250, height=40)
botao_config.pack(pady=15)

# 6. Botão de Sair (Vermelho)
# O 'command=menu.quit' faz o programa fechar sozinho quando o botão é clicado
botao_sair = ctk.CTkButton(menu, text="Sair do Sistema", fg_color="red", hover_color="darkred", width=250, height=40, command=menu.quit)
botao_sair.pack(pady=30)

# 7. Mantém a janela aberta na sua tela
menu.mainloop()

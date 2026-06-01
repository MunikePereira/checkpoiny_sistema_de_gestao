
from tkinter import Tk
from banco_dados.banco import criar_produto
from tela.inicial import tela_menu

if __name__ == "__main__":
    criar_produto()
    janela = Tk()
    janela.title("Meu Sistema")
    janela.geometry("400x400")
    tela_menu(janela)
    
    janela.mainloop()

import sqlite3
from datetime import datetime
def conectar():
    return sqlite3.connect("banco_principal.db")


def criar_produto():
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produtos(
                id INTEGER PRIMARY KAY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco DECIMAL(6,3),
                quantidade INTEGER NOT NULL
                data_de_inserido DATE NOT NULL
                )

            """)
        conexao.commit()
        print("OK")
    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    finally:
        if conexao:
            conexao.close()

def cadastrar_produto(nome, preco, quantidade):
    try:
        date_atual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT INTO produtos(nome, preco, quantidade, data_inserido)
            VALUES(?,?,?,?)

            """, (nome, preco, quantidade, date_atual))
        conexao.commit()
        print("Produto Criado!")
    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    finally:
        if conexao:
            conexao.close()
    


def listar_produto():
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT id, FROM produtos
        """)
        resultados = cursor.fetchall()
    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    

def atualizar_produto(id, novo_nome, novo_preco, nova_quantidade):
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = """
        UPDATE produtos
        SET nome = COALESCE(?, nome),
            preco = COALESCE(?,preco),
            quantidade = COALESCE(?, quantidade)
        WHERE id = ?
        """
        cursor.execute(sql, (id, novo_nome, novo_preco, nova_quantidade))
        conexao.commit()
    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    finally:
        if conexao:
            conexao.close()
def excluir_produto():
    pass


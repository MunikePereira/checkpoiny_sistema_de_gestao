import sqlite3
from datetime import datetime
def conectar():
    return sqlite3.connect("banco_principal.db")


def criar_produto():
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produtos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco DECIMAL(6,3),
                quantidade INTEGER NOT NULL,
                data_inserido DATE NOT NULL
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
    conexao = None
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
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT id, nome, preco, quantidade, data_inserido FROM produtos 
        """)
        resultados = cursor.fetchall()
        return resultados
    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    finally:
        if conexao:
            conexao.close()
    
    

def atualizar_produto(id, novo_nome, novo_preco, nova_quantidade):
    conexao = None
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
        cursor.execute(sql, (novo_nome, novo_preco, nova_quantidade, id))
        conexao.commit()

        print("Produto atualizado com sucesso!")

    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    finally:
        if conexao:
            conexao.close()


def excluir_produto(id_deletado):
    conexao = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql_del = "DELETE FROM produtos WHERE id = ?"
        cursor.execute(sql_del, (id_deletado, ))
        conexao.commit()

        if cursor.rowcount == 0:
            print("Produto apagado não existe!")
        else:
            print("Produto apagado com sucesso!")
    except sqlite3.Error as erro:
        print(f"Erro: {erro}")
    finally:
        if conexao:
            conexao.close()

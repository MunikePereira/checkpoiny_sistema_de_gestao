import os
import sys
PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PASTA_RAIZ not in sys.path:
    sys.path.append("C:\\Users\\spere\\OneDrive\\Desktop\\chekpoints\\checkpoiny_sistema_de_gestao")
from banco_dados.banco import cadastrar_produto, atualizar_produto, excluir_produto


def processamento_cadastro(nome, preco, quantidade):
    if nome == "" or preco == "" or quantidade == "":
        return False, "Campos vazios!"

    try: #transfroma o numero em inteiro 123
        preco = float(preco)
        quantidade = int(quantidade)
        if preco < 0 or quantidade < 0:
            return False, "Dados Invalidos"
    except ValueError: #avisa se forem numeros escritos ABC
        return False, "Erro nos números!"  
    
    cadastrar_produto(nome, preco, quantidade)
    return True, "Produtos Cadastrados"


def processando_atualizaca(id, nome_att, preco_att, quantidade_att):
    if id == "":
        return False, "Campo obrigatorio!"
        
    try: #transfroma o numero em inteiro 123
        id = int(id)
        preco_att = float(preco_att)
        quantidade_att = int(quantidade_att)
        if preco_att < 0 or quantidade_att < 0:
            return False, "Dados Invalidos"
    except ValueError: #avisa se forem numeros escritos ABC
        return False, "Erro nos números!"  
    
    atualizar_produto(id, nome_att, preco_att, quantidade_att)
    return True, "Produtos Atualizado"


def processar_excluir(id):
    try:
        if id == "":
            return False, "Campo Obrigatorio!"
        
        id = int(id)
    except ValueError: #avisa se forem numeros escritos ABC
        return False, "Erro nos números!"  
    
    excluir_produto(id)
    return True, "Produtos Excluido com Sucesso!"


    

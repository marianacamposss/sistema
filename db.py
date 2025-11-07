import mysql.connector

def conectar ():
    conexao= mysql.connector.connect(
        host='localhost',
        user='root',
        password='senai',
        database='saep_db'
    )

    cursor = conexao.cursor(dictionary=True)
    return conexao, cursor

def buscar_usuario(nome, senha):
    conexao, cursor = conectar()
    cursor.execute(f"SELECT * FROM usuario WHERE nome ='{nome}' AND senha = '{senha}' ")
    usuario = cursor.fetchone()
    conexao.close()
    return usuario

def listar_produtos():
    conexao, cursor = conectar()
    cursor.execute(f"SELECT * FROM produto ORDER BY nome")
    produtos = cursor.fetchall()
    conexao.close()
    return produtos

# def listar_estoque():
#     conexao, cursor = conectar()
#     cursor.execute(f"SELECT * FROM estoque ORDER BY nome")
#     produtos = cursor.fetchall()
#     conexao.close()
#     return produtos

def cadastrar_produto(nome, descricao, categoria, quantidade, estoque_minimo):
    conexao, cursor = conectar()
    cursor.execute(f"INSERT INTO produto VALUES (null,'{nome}','{descricao}','{categoria}',{quantidade},{estoque_minimo})")
    conexao.commit()
    conexao.close()
    return True

def atualizar_produto(id,nome, descricao, categoria, quantidade, estoque_minimo):
    conexao, cursor = conectar()
    cursor.execute(f"UPDATE produto SET nome='{nome}', descricao='{descricao}', categoria='{categoria}', quantidade={quantidade}, estoque_minimo={estoque_minimo} WHERE idProduto= {id} ")
    conexao.commit()
    conexao.close()
    return True

def excluir_produto(id):
    conexao, cursor = conectar()
    cursor.execute(f"DELETE FROM produto WHERE idProduto = {id}")
    conexao.commit()
    conexao.close()
    return True
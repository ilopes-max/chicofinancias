from src.database.conexao import Conexao
import mysql.connector

class Usuario():
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(login: str, senha:str) -> bool:
       conexao, cursor =  Conexao().conectar()
       
       if conexao== None:
           print("Erro ao tentar conectar!!")
           return False
       
       try:
        cursor.execute("""INSERT INTO tb_usuarios(senha, login)
        VALUES(%s, %s)""",
        [senha, login])
        conexao.commit()
        conexao.close()
        return True
       except BaseException as e:
        print(f"Erro ao inserir:{e}")
        return False

    @staticmethod
    def verificar(login:str, senha:str)-> dict:
        conexao, cursor = Conexao().conectar()
        if conexao==None:
           print("Erro ao verificar!!")
           return {}
        cursor.execute("""
        SELECT id_usuario, login, senha FROM tb_usuarios
        WHERE login = %s
        AND senha = %s;
        """,
        [login,senha])
        resultado = cursor.fetchone()
        conexao.close()
        return resultado

          
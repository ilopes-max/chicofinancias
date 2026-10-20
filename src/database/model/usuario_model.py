from src.database.conexao import Conexao
import mysql.connector

class Usuario():
    def __iniit__(self):
        pass

    @staticmethod
    def cadastrar(login: str, senha:str) -> bool:
       conexao, cursor =  Conexao().conectar()
       cursor.execute("""INSERT INTO tb_usuarios(senha, usuario)
       VALUES(%s, %s)""",
       [senha, login])
       conexao.commit()
       conexao.close()
       return True
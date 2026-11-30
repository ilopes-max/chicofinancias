# Importa a conexão com o banco de dados.
from src.database.conexao import Conexao

# Importa a biblioteca para trabalhar com o MySQL.
import mysql.connector

# Classe que cuida dos usuários.
class Usuario():
    def __init__(self):
        pass

    # Cadastra um novo usuário.
    @staticmethod
    def cadastrar(login: str, senha:str) -> bool:

       # Faz a conexão com o banco de dados.
       conexao, cursor =  Conexao().conectar()

       # Verifica se conseguiu conectar.
       if conexao== None:
           print("Erro ao tentar conectar!!")
           return False

       try:
        # Guarda o login e a senha do novo usuário no banco de dados.
        cursor.execute("""INSERT INTO tb_usuarios(senha, login)
        VALUES(%s, %s)""",
        [senha, login])

        # Salva o cadastro do usuário.
        conexao.commit()
        conexao.close()

        # Avisa que o usuário foi cadastrado.
        return True
       except BaseException as e:
        # Mostra uma mensagem se acontecer algum erro.
        print(f"Erro ao inserir:{e}")
        return False

    # Verifica se o login e a senha estão corretos.
    @staticmethod
    def verificar(login:str, senha:str)-> dict:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if conexao==None:
           print("Erro ao verificar!!")
           return {}

        # Procura um usuário que tenha o login e a senha informados.
        cursor.execute("""
        SELECT id_usuario, login, senha FROM tb_usuarios
        WHERE login = %s
        AND senha = %s;
        """,
        [login,senha])

        # Pega as informações do usuário encontrado.
        resultado = cursor.fetchone()

        # Fecha a conexão com o banco de dados.
        conexao.close()

        # Devolve as informações do usuário.
        return resultado
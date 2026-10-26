import mysql.connector
class Conexao:
    def __init__(self):
        pass

    @staticmethod
    def conectar() -> list:
        try:
            conexao = mysql.connector.connect(host="127.0.0.1",
                                          port="3306",
                                          user="root",
                                          password="root",
                                          database="chicofinancias")
            cursor = conexao.cursor(dictionary=True)

            return conexao,cursor
        except ImportError as e:
            print("ERRO: {e}")
            return None, None
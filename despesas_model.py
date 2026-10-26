from src.database.conexao import Conexao

class Despesa:
    def __init__(self):
        pass

    @staticmethod
    def incluir(id_categoria: int, descricao: str, valor: float, data: str)-> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print('Erro ao conectar')
            return None
        try:
            cursor.execute("""INSERT INTO tb_despesas (
    id_categoria,
    dt_despesa,
    valor, 
    descricao) VALUES (%s, %s, %s,%s,%s)""", [id_categoria,data,valor,descricao])
            id_categoria = cursor.lastrowid
            conexao.commit()
            conexao.close()
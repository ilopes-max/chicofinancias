from src.database.conexao import Conexao

class Despesa:
    def __init__(self):
        pass

    @staticmethod
    def incluir(id_usuario: int, id_categoria: int, descricao: str, valor: float, data) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return False
        try:
            cursor.execute(
                """INSERT INTO tb_despesas (id_usuario, id_categoria, descricao, valor, dt_despesa) 
                VALUES (%s, %s, %s, %s, %s)""",
                [id_usuario, id_categoria, descricao, valor, data]
            )
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            conexao.rollback()
            conexao.close()
            return False
    @staticmethod
    def recuperar_todos(id_usuario:int)->list:
        conexao, cursor = Conexao().conectar()

        cursor.execute("""
                            SELECT tb_despesas.id_usuario,tb_categorias.nome,tb_despesas.descricao,tb_despesas.valor,tb_despesas.dt_despesa,tb_despesas.id_despesas from tb_despesas
                            inner join tb_categorias on tb_categorias.id_categoria = tb_despesas.id_categoria
                            WHERE tb_despesas.id_usuario = %s
                        """,[id_usuario])
        despesa = cursor.fetchall()
        conexao.close()
        return despesa
    @staticmethod
    def recuperar_por_categoria(id_usuario:int, id_categoria:int) -> list:
        conexao,cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao conectar")
            return False
        
        try:
            cursor.execute("""
SELECT id_despesa, id_usuario,valor, dt_despesa, descricao, id_categoria
                           FROM tb_despesas
                           WHERE id_usuario = %s
                           AND id_categoria =  %s;
                           """, [id_usuario, id_categoria])
            despesas = cursor.fetchall()
            conexao.close()
            return despesas
        except Exception as erro:
            print(f"ERRO AO INSERIR:{erro}")
            return False
    def excluir(id_despesa:int) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print('erro ao conectar')
            return False
        try:
            cursor.execute("DELETE FROM tb_despesas where id_despesas = %s", [id_despesa])
            resultado = cursor.fetchone()
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao excluir{e}")
            conexao.rollback()
            return False
    @staticmethod
    def alterar(id_despesa:int,id_categoria: int, descricao: str, valor: float, data: str)-> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print('Erro ao conectar')
            return False
        try:
            cursor.execute("""UPDATE tb_despesas SET
                           id_categoria= %s,
                           descricao = %s,
                           valor=%s
                           dt_despesa = %s
                           WHERE 
                           id_despesa= %s
                           AND id_usuario = %s;""", [id_categoria,descricao,valor,id_despesa,data])
            id_categoria = cursor.lastrowid
            conexao.commit()
            conexao.close()
        except Exception as erro:
            print(f"ERRO AO ALTERAR:{erro}")
            return False
    
        
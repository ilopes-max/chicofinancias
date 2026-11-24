from src.database.conexao import Conexao

class Categoria:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(nome_categoria:str, id_usuario:int)-> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print('Erro ao conectar')
            return None
        try:
            cursor.execute("""INSERT INTO tb_categorias (nome, id_usuario) VALUES(%s,%s) """, [nome_categoria,id_usuario])
            id_categoria = cursor.lastrowid

            conexao.commit()
            conexao.close()
            return id_categoria
        except Exception as e:
            print(f"erro ao adicionar{e}")
            return None
    
    @staticmethod
    def excluir(id_categoria: int) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print('Erro ao conectar')
            return False
        try:
            cursor.execute("DELETE FROM tb_categorias WHERE id_categoria = %s", [id_categoria])
            conexao.commit()  # Salva a exclusão no banco
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao excluir: {e}")
            conexao.rollback()
            conexao.close()
            return False

    @staticmethod
    def recuperar(id_usuario:int)->list:
        conexao, cursor = Conexao().conectar()

        cursor.execute("SELECT id_categoria, nome, id_usuario FROM tb_categorias WHERE id_usuario = %s;",[id_usuario])
        categorias = cursor.fetchall()
        conexao.close()
        return categorias


# Importa a conexão com o banco de dados.
from src.database.conexao import Conexao

# Classe que cuida das categorias.
class Categoria:
    def __init__(self):
        pass

    # Adiciona uma nova categoria no banco de dados.
    @staticmethod
    def adicionar(nome_categoria:str, id_usuario:int)-> int:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if not conexao:
            print('Erro ao conectar')
            return None
        try:
            # Guarda a nova categoria no banco de dados.
            cursor.execute("""INSERT INTO tb_categorias (nome, id_usuario) VALUES(%s,%s) """, [nome_categoria,id_usuario])

            # Pega o número da categoria que acabou de ser criada.
            id_categoria = cursor.lastrowid

            # Salva a nova categoria.
            conexao.commit()
            conexao.close()

            # Devolve o número da categoria criada.
            return id_categoria
        except Exception as e:
            # Mostra uma mensagem se acontecer algum erro.
            print(f"erro ao adicionar{e}")
            return None

    # Exclui uma categoria do banco de dados.
    @staticmethod
    def excluir(id_categoria: int) -> bool:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if not conexao:
            print('Erro ao conectar')
            return False
        try:
            # Procura a categoria pelo número e apaga ela.
            cursor.execute("DELETE FROM tb_categorias WHERE id_categoria = %s", [id_categoria])

            # Salva a exclusão no banco de dados.
            conexao.commit()  # Salva a exclusão no banco
            conexao.close()

            # Avisa que a categoria foi excluída.
            return True
        except Exception as e:
            # Mostra uma mensagem se acontecer algum erro.
            print(f"Erro ao excluir: {e}")

            # Desfaz a exclusão se acontecer algum erro.
            conexao.rollback()
            conexao.close()

            # Avisa que não foi possível excluir.
            return False

    # Mostra todas as categorias de um usuário.
    @staticmethod
    def recuperar(id_usuario:int)->list:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Procura as categorias que pertencem ao usuário.
        cursor.execute("SELECT id_categoria, nome, id_usuario FROM tb_categorias WHERE id_usuario = %s;",[id_usuario])

        # Guarda todas as categorias encontradas.
        categorias = cursor.fetchall()

        # Fecha a conexão com o banco de dados.
        conexao.close()

        # Devolve a lista de categorias encontradas.
        return categorias


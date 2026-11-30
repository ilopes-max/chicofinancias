# Importa a conexão com o banco de dados.
from src.database.conexao import Conexao

# Classe que cuida das despesas.
class Despesa:
    def __init__(self):
        pass

    # Adiciona uma nova despesa.
    @staticmethod
    def incluir(id_usuario: int, id_categoria: int, descricao: str, valor: float, data) -> bool:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if not conexao:
            return False
        try:
            # Guarda as informações da despesa no banco de dados.
            cursor.execute(
                """INSERT INTO tb_despesas (id_usuario, id_categoria, descricao, valor, dt_despesa) 
                VALUES (%s, %s, %s, %s, %s)""",
                [id_usuario, id_categoria, descricao, valor, data]
            )

            # Salva a nova despesa.
            conexao.commit()
            conexao.close()

            # Avisa que a despesa foi adicionada.
            return True
        except Exception as e:
            # Mostra uma mensagem se acontecer algum erro.
            print(f"ERRO AO INSERIR: {e}")
            conexao.rollback()
            conexao.close()
            return False

    # Mostra todas as despesas de um usuário.
    @staticmethod
    def recuperar_todos(id_usuario:int)->list:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Procura as despesas e os nomes das categorias de cada uma.
        cursor.execute("""
                            SELECT tb_despesas.id_usuario,tb_categorias.nome,tb_despesas.descricao,tb_despesas.valor,tb_despesas.dt_despesa,tb_despesas.id_despesas from tb_despesas
                            inner join tb_categorias on tb_categorias.id_categoria = tb_despesas.id_categoria
                            WHERE tb_despesas.id_usuario = %s
                        """,[id_usuario])

        # Guarda todas as despesas encontradas.
        despesa = cursor.fetchall()

        # Fecha a conexão com o banco de dados.
        conexao.close()

        # Devolve a lista de despesas.
        return despesa

    # Mostra as despesas de uma categoria escolhida.
    @staticmethod
    def recuperar_por_categoria(id_usuario:int, id_categoria:int) -> list:

        # Faz a conexão com o banco de dados.
        conexao,cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if not conexao:
            print("Erro ao conectar")
            return False

        try:
            # Procura as despesas do usuário dentro da categoria escolhida.
            cursor.execute("""
SELECT id_despesa, id_usuario,valor, dt_despesa, descricao, id_categoria
                           FROM tb_despesas
                           WHERE id_usuario = %s
                           AND id_categoria =  %s;
                           """, [id_usuario, id_categoria])

            # Guarda as despesas encontradas.
            despesas = cursor.fetchall()
            conexao.close()

            # Devolve a lista de despesas.
            return despesas
        except Exception as erro:
            # Mostra uma mensagem se acontecer algum erro.
            print(f"ERRO AO INSERIR:{erro}")
            return False

    # Apaga uma despesa pelo seu número.
    def excluir(id_despesa:int) -> bool:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if not conexao:
            print('erro ao conectar')
            return False
        try:
            # Procura a despesa pelo número e apaga ela.
            cursor.execute("DELETE FROM tb_despesas where id_despesas = %s", [id_despesa])

            # Salva a exclusão no banco de dados.
            resultado = conexao.commit()
            conexao.close()

            # Avisa que a despesa foi excluída.
            return True
        except Exception as e:
            # Mostra uma mensagem se acontecer algum erro.
            print(f"Erro ao excluir{e}")
            conexao.rollback()
            return False

    # Altera as informações de uma despesa.
    @staticmethod
    def alterar(id_despesa:int,id_categoria: int, descricao: str, valor: float, data: str)-> int:

        # Faz a conexão com o banco de dados.
        conexao, cursor = Conexao().conectar()

        # Verifica se conseguiu conectar.
        if not conexao:
            print('Erro ao conectar')
            return False
        try:
            # Atualiza as informações da despesa escolhida.
            cursor.execute("""UPDATE tb_despesas SET
                           id_categoria= %s,
                           descricao = %s,
                           valor=%s
                           dt_despesa = %s
                           WHERE 
                           id_despesa= %s
                           AND id_usuario = %s;""", [id_categoria,descricao,valor,id_despesa,data])

            # Pega o número da categoria.
            id_categoria = cursor.lastrowid

            # Salva as alterações no banco de dados.
            conexao.commit()
            conexao.close()
        except Exception as erro:
            # Mostra uma mensagem se acontecer algum erro.
            print(f"ERRO AO ALTERAR:{erro}")
            return False
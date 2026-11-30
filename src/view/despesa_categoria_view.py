# Importa o Flet para criar a tela do aplicativo.
import flet as ft

# Importa a classe que cuida dos usuários.
from src.model.usuario_model import Usuario

# Classe que cria a tela de despesas por categoria.
class DespesaCategoriaUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        # Guarda a página do aplicativo.
        self.pagina = pagina

        # Define o endereço dessa tela.
        self.route = "/despesas_categoria"

        # Define a cor de fundo da tela.
        self.bgcolor ="#FFEEFA"

        # Coloca os itens no centro da tela.
        self.horizontal_alignment ="center"

        # Também deixa os itens no centro na vertical.
        self.vertical_alignment = "center"

        # Cria o título da tela.
        titulo = ft.Text(value="Página Despesas po Categoria",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")

        # Coloca o título na tela.
        self.controls =[titulo]
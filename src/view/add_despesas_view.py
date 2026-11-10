import flet as ft
from src.model.usuario_model import Usuario
class AddDespesaUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/add_despesas"
        self.bgcolor ="#FFEEFA"
        self.horizontal_alignment ="center"
        
        self.vertical_alignment = "center"

        titulo = ft.Text(value="Página Adicionar Despesas",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")
        
        self.controls =[titulo]
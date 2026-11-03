import flet as ft
from src.model.usuario_model import Usuario
class CadastroUsuarioView(ft.View):
    def __init__(self, pg:ft.Page):
        super().__init__()
        self.bgcolor="#EED7FF"
        self.horizontal_alignment = "center"
        self.spacing = 20
        self.vertical_alignment = "center"

    
        titulo = ft.Text(value="Cadastro de Usuario",
                         size=40,
                        font_family="Georgia",
                        color="#500088",
                        )
        campo_valor1 = ft.TextField(label= "Novo usuário",
                                    border_color="#500088",
                                    border_radius= 10,
                                    border_width=2.5
                                    )
                            
        campo_valor2 = ft.TextField(label= "SENHA",
                                    border_color="#500088",
                                    border_radius=10,
                                    border_width=2.5,
                                    password=True,
                                    can_reveal_password=True,
                                    obscuring_character="*")
                                    
        linha_valor = ft.Row(controls=[campo_valor1,campo_valor2],
                         alignment="center")
        botao_cadastrar = ft.Button(content="CADASTRAR",
                      height=40,
                      color="#500088",
                      bgcolor= "#BC90DB",
                      on_click=self.cadastar
                    )
        botao2 = ft.Button(content="VOLTAR",
                      height=40,
                      color="#500088",
                      bgcolor= "#BC90DB",
                    )
        linha_botao = ft.Row(controls=[botao_cadastrar,botao2],
                             alignment="center")
        


        self.controls =[titulo, linha_valor,linha_botao]
    def cadastar(self):
        usuario = self.campo_valor1.value
        senha = self.campo_valor2.value
        Usuario().cadastrar(usuario,senha)
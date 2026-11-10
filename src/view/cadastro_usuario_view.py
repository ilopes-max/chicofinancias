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
        self.campo_valor1 = ft.TextField(label= "Novo usuário",
                                    border_color="#500088",
                                    border_radius= 10,
                                    border_width=2.5
                                    )
                            
        self.campo_valor2 = ft.TextField(label= "SENHA",
                                    border_color="#500088",
                                    border_radius=10,
                                    border_width=2.5,
                                    password=True,
                                    can_reveal_password=True,
                                    obscuring_character="*")
                                    
        linha_valor = ft.Row(controls=[self.campo_valor1,self.campo_valor2],
                         alignment="center")
        botao_cadastrar = ft.Button(content="CADASTRAR",
                      height=40,
                      color="#500088",
                      bgcolor= "#BC90DB",
                      on_click=self.cadastrar
                    )
        botao2 = ft.Button(content="VOLTAR",
                      height=40,
                      color="#500088",
                      bgcolor= "#BC90DB",
                    )
        linha_botao = ft.Row(controls=[botao_cadastrar,botao2],
                             alignment="center")
        voltar_login = ft.Button(content="Voltar para Login",
                      color="#500088",
                      bgcolor="#BC90DB",
                      width=210,
                      on_click=self.voltar_login)
        


        self.controls =[titulo, linha_valor,linha_botao]
    def cadastrar(self):
        usuario = self.campo_valor1.value
        senha = self.campo_valor2.value
        if usuario == "" or senha == "":
            self.page.show_dialog(ft.SnackBar(ft.Text("Peencha todos os campos"), bgcolor="#1A1AB6"))
            return
        resultado = Usuario().cadastrar(usuario,senha)

        if resultado:
            #SNAKBAR Mostrando que deu Certo
            self.page.show_dialog(ft.SnackBar(ft.Text("Cadastro efeituado com sucesso!"), bgcolor="#21a517"))
        else:
            self.page.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o adiministrador"), bgcolor="#e0101f"))
            
    async def voltar_login(self):
        await self.page.push_route("/login")
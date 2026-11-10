from src.model.usuario_model import Usuario
import flet as ft
class CadastroUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/cadastro"
        self.bgcolor ="#FFEEFA"
        self.horizontal_alignment ="center"
        
        self.vertical_alignment = "center"

        titulo = ft.Text(value="CADATRO DE USUÁRIO",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")
        
        self.campo_novo_usuario = ft.TextField(label="Novo Usuário",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10)
        
        self.campo_nova_senha = ft.TextField(label="Senha",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                password=True,
                                can_reveal_password=True)
        
        botao_cadastrar = ft.Button(content="Cadastrar",
                      color="#7A0047",
                      bgcolor="#FFEEFA",
                      width=210,
                      on_click=self.cadastrar)
        
        voltar_login = ft.Button(content="Voltar para Login",
                      color="#7A0047",
                      bgcolor="#FFEEFA",
                      width=210,
                      on_click=self.voltar_login)

        self.controls = [titulo, 
                         self.campo_novo_usuario,
                         self.campo_nova_senha,
                         botao_cadastrar,
                         voltar_login]



    def cadastrar(self):
        login = self.campo_novo_usuario.value
        senha = self.campo_nova_senha.value
        if login == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Peencha todos os campos"), bgcolor="#B5B5FF"))
            return
        resultado = Usuario().cadastrar(login,senha)

        if resultado == True:
            #SNAKBAR Mostrando que deu Certo
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro efeituado com sucesso!"), bgcolor="#ceffcb"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o adiministrador"), bgcolor="#ffa0a6"))


    async def voltar_login(self):
        await self.pagina.push_route("/login")

from src.model.usuario_model import Usuario
import flet as ft
class LoginUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/login"
        self.bgcolor ="#EED7FF"
        self.horizontal_alignment ="center"
        
        self.vertical_alignment = "center"

        titulo = ft.Text(value="Login do Usuário",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#500088")
        
        self.campo_login_usuario = ft.TextField(label="Usuário",
                                border_color="#500088",
                                border_radius=10,
                                border_width=2.5,
                                margin=10)
        
        self.campo_login_senha = ft.TextField(label="Senha",
                                border_color="#500088",
                                border_radius=10,
                                border_width=2.5,
                                password=True,
                                can_reveal_password=True)
        
        botao_entrar = ft.Button(content="Entrar",
                      color="#500088",
                      bgcolor="#E2B9FF",
                      width=210,
                      on_click=self.verificar)
        
        ir_cadastrar = ft.Button(content="Cadastrar Novo Usuário",
                      color="#500088",
                      bgcolor="#E2B9FF",
                      width=210,
                      on_click=self.ir_cadastro)
        
        
        self.controls=[titulo,
                       self.campo_login_usuario,
                       self.campo_login_senha,
                       botao_entrar,
                       ir_cadastrar]
        

    async def verificar(self):
        usuario = self.campo_login_usuario.value
        senha = self.campo_login_senha.value
        if usuario == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Peencha todos os campos"), bgcolor="#1A1AB6"))
            return
        resultado = Usuario().verificar(usuario,senha)

        if resultado:
            await self.entrar()
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao entrar. Entre em contato com o adiministrador"), bgcolor="#e0101f"))
    

    async def entrar(self):
        await self.pagina.push_route("/principal")
        

    async def ir_cadastro(self):
        await self.pagina.push_route("/cadastro")
# Importa a classe que cuida dos usuários.
from src.model.usuario_model import Usuario

# Importa o Flet para criar a tela do aplicativo.
import flet as ft

# Classe que cria a tela de cadastro de usuários.
class CadastroUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        # Guarda a página do aplicativo.
        self.pagina = pagina

        # Define o endereço dessa tela.
        self.route = "/cadastro"

        # Define a cor de fundo da tela.
        self.bgcolor ="#FFEEFA"

        # Coloca os itens no centro da tela.
        self.horizontal_alignment ="center"

        # Também deixa os itens no centro na vertical.
        self.vertical_alignment = "center"

        # Cria o título da tela.
        titulo = ft.Text(value="CADATRO DE USUÁRIO",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")

        # Cria um campo para escrever o nome do novo usuário.
        self.campo_novo_usuario = ft.TextField(label="Novo Usuário",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10)

        # Cria um campo para escrever a senha.
        self.campo_nova_senha = ft.TextField(label="Senha",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                password=True,
                                can_reveal_password=True)

        # Cria o botão para cadastrar o usuário.
        botao_cadastrar = ft.Button(content="Cadastrar",
                      color="#7A0047",
                      bgcolor="#FFEEFA",
                      width=210,
                      on_click=self.cadastrar)

        # Cria o botão para voltar para a tela de login.
        voltar_login = ft.Button(content="Voltar para Login",
                      color="#7A0047",
                      bgcolor="#FFEEFA",
                      width=210,
                      on_click=self.voltar_login)

        # Coloca todos os itens na tela.
        self.controls = [titulo, 
                         self.campo_novo_usuario,
                         self.campo_nova_senha,
                         botao_cadastrar,
                         voltar_login]


    # Função que faz o cadastro do usuário.
    def cadastrar(self):

        # Pega o nome escrito no campo de usuário.
        login = self.campo_novo_usuario.value

        # Pega a senha escrita no campo de senha.
        senha = self.campo_nova_senha.value

        # Verifica se algum campo está vazio.
        if login == "" or senha == "":

            # Mostra uma mensagem pedindo para preencher os campos.
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Peencha todos os campos"), bgcolor="#B5B5FF"))
            return

        # Envia o nome e a senha para salvar o usuário.
        resultado = Usuario().cadastrar(login,senha)

        # Verifica se o cadastro deu certo.
        if resultado == True:

            # Mostra uma mensagem avisando que o cadastro foi realizado.
            # SNAKBAR Mostrando que deu Certo
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro efeituado com sucesso!"), bgcolor="#18b810"))
        else:

            # Mostra uma mensagem avisando que aconteceu um erro.
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o adiministrador"), bgcolor="#ffa0a6"))


    # Função que volta para a tela de login.
    async def voltar_login(self):

        # Abre a tela de login.
        await self.pagina.push_route("/login")
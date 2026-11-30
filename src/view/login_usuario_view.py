# Importa a classe Usuario, que é responsável por cuidar das informações dos usuários.
from src.model.usuario_model import Usuario

# Importa a biblioteca Flet, que usamos para criar as telas, botões e campos.
import flet as ft


# Cria uma classe chamada LoginUsuarioView.
# Ela é responsável por montar a tela de login do usuário.
class LoginUsuarioView(ft.View):

    # Essa função é executada quando a tela de login é criada.
    # O pagina representa a página onde as coisas vão aparecer.
    def __init__(self,pagina:ft.Page):

        # Prepara a tela usando as configurações originais do Flet.
        super().__init__()

        # Guarda a página para podermos usá-la em outras funções.
        self.pagina = pagina

        # Define o endereço dessa tela dentro do programa.
        self.route = "/login"

        # Escolhe a cor de fundo da tela, que é um rosa bem clarinho.
        self.bgcolor ="#FFEEFA"

        # Faz com que os elementos fiquem alinhados no centro, na horizontal.
        self.horizontal_alignment ="center"

        # Faz com que os elementos também fiquem alinhados no centro, na vertical.
        self.vertical_alignment = "center"

        # Cria o título que vai aparecer na tela.
        titulo = ft.Text(value="LOGIN DO USUÁRIO",

                        # Define o tamanho das letras.
                        size = 25,

                        # Escolhe o estilo da letra.
                        font_family="Georgia",

                        # Deixa as letras em negrito.
                        weight=ft.FontWeight.BOLD,

                        # Escolhe a cor das letras.
                        color="#7A0047")

        # Cria um campo onde o usuário vai digitar seu nome de usuário.
        self.campo_login_usuario = ft.TextField(label="Usuário",

                                # Escolhe a cor da borda do campo.
                                border_color="#9E6084",

                                # Deixa os cantinhos da caixa arredondados.
                                border_radius=10,

                                # Define a grossura da borda.
                                border_width=2.5,

                                # Coloca um espacinho ao redor do campo.
                                margin=10)

        # Cria outro campo, agora para o usuário digitar sua senha.
        self.campo_login_senha = ft.TextField(label="Senha",

                                # Escolhe a cor da borda.
                                border_color="#9E6084",

                                # Deixa os cantinhos arredondados.
                                border_radius=10,

                                # Define a grossura da borda.
                                border_width=2.5,

                                # Esconde os caracteres da senha enquanto a pessoa digita.
                                password=True,

                                # Permite clicar em um botão para mostrar ou esconder a senha.
                                can_reveal_password=True)

        # Cria o botão Entrar.
        botao_entrar = ft.Button(content="Entrar",

                      # Escolhe a cor do texto do botão.
                      color="#7A0047",

                      # Escolhe a cor de fundo do botão.
                      bgcolor="#FFEEFA",

                      # Define a largura do botão.
                      width=210,

                      # Quando o usuário clicar, chama a função verificar.
                      on_click=self.verificar)

        # Cria o botão para cadastrar um novo usuário.
        ir_cadastrar = ft.Button(content="Cadastrar Novo Usuário",

                      # Escolhe a cor das letras.
                      color="#7A0047",

                      # Escolhe a cor de fundo.
                      bgcolor="#FFEEFA",

                      # Define a largura do botão.
                      width=210,

                      # Quando clicar, chama a função ir_cadastro.
                      on_click=self.ir_cadastro)


        # Coloca todos os elementos na tela, na ordem em que devem aparecer:
        # primeiro o título, depois os campos de usuário e senha,
        # depois o botão Entrar e, por último, o botão Cadastrar Novo Usuário.
        self.controls=[titulo,
                       self.campo_login_usuario,
                       self.campo_login_senha,
                       botao_entrar,
                       ir_cadastrar]


    # Essa função verifica se o usuário digitou as informações corretamente.
    # O async permite que a função espere outras tarefas terminarem.
    async def verificar(self):

        # Pega o que o usuário escreveu no campo de nome de usuário.
        login = self.campo_login_usuario.value

        # Pega o que o usuário escreveu no campo de senha.
        senha = self.campo_login_senha.value

        # Verifica se o campo de usuário OU o campo de senha estão vazios.
        if login == "" or senha == "":

            # Mostra uma mensagem avisando que todos os campos precisam ser preenchidos.
            # O SnackBar é uma mensagem que aparece na tela por um tempinho.
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Peencha todos os campos"), bgcolor="#C0C0FF"))

            # Para a função aqui, porque não adianta continuar se os campos estão vazios.
            return

        # Pede para a classe Usuario conferir se o login e a senha estão corretos.
        # O resultado será guardado na variável resultado.
        resultado = Usuario().verificar(login,senha)

        # Verifica se o resultado encontrado é verdadeiro.
        # Isso significa que o usuário foi encontrado e conseguiu fazer login.
        if resultado:

            # Guarda as informações do usuário conectado na memória da sessão.
            # Assim, outras telas conseguem saber quem está usando o programa.
            self.page.session.store.set("usuario_logado", resultado)

            # Se o login estiver correto, chama a função entrar para ir à próxima tela.
            await self.entrar()

        # Se o login ou a senha estiverem incorretos, entra aqui.
        else:

            # Mostra uma mensagem avisando que não foi possível entrar.
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao entrar. Entre em contato com o adiministrador"), bgcolor="#ffacb2"))


    # Essa função serve para levar o usuário até a tela principal.
    # O async permite que ela espere a mudança de página acontecer.
    async def entrar(self):

        # Muda a tela atual para a tela principal do programa.
        await self.pagina.push_route("/principal")


    # Essa função serve para levar o usuário até a tela de cadastro.
    async def ir_cadastro(self):

        # Muda a tela atual para a tela onde um novo usuário pode se cadastrar.
        await self.pagina.push_route("/cadastro")
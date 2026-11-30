# Importa a biblioteca Flet, que usamos para criar telas e elementos visuais.
import flet as ft

# Importa a classe Usuario, que cuida das informações dos usuários.
from src.model.usuario_model import Usuario


# Cria uma classe chamada PrincipalUsuarioView.
# Ela é responsável por montar a tela principal do usuário.
class PrincipalUsuarioView(ft.View):

    # Essa função é executada quando a tela principal é criada.
    # O pagina representa a página onde os elementos vão aparecer.
    def __init__(self,pagina:ft.Page):

        # Prepara a tela usando as configurações originais do Flet.
        super().__init__()

        # Guarda a página para podermos utilizá-la em outras partes do código.
        self.pagina = pagina

        # Define o endereço dessa tela dentro do programa.
        self.route = "/principal"

        # Pega as informações do usuário que fez login.
        # É como pegar a fichinha com os dados da pessoa que entrou no programa.
        dados_usuario = pagina.session.store.get("usuario_logado")

        # Pega o nome de login do usuário que está conectado.
        # Assim, o programa sabe o nome de quem está usando a tela.
        nome_usuario = dados_usuario.get("login")


        # Escolhe a cor de fundo da tela, que é um rosa bem clarinho.
        self.bgcolor ="#FFEEFA"

        # Faz com que os elementos fiquem alinhados no centro, na horizontal.
        self.horizontal_alignment ="center"

        # Faz com que os elementos também fiquem alinhados no centro, na vertical.
        self.vertical_alignment = "center"

        # Cria um texto de boas-vindas.
        # O f antes das aspas permite colocar o nome do usuário dentro da frase.
        # Por exemplo: "Seja Bem-vindo, Maria".
        titulo = ft.Text(value=f"Seja Bem-vindo, {nome_usuario}",

                        # Define o tamanho das letras.
                        size = 25,

                        # Escolhe o estilo da letra.
                        font_family="Georgia",

                        # Deixa as letras em negrito.
                        weight=ft.FontWeight.BOLD,

                        # Escolhe a cor do texto.
                        color="#7A0047")

        # Coloca o título de boas-vindas na tela.
        # Assim, quando o usuário entrar, ele verá a mensagem com seu nome.
        self.controls =[titulo]
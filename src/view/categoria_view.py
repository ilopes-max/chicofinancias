# Importa o Flet para criar a tela do aplicativo.
import flet as ft

# Importa a classe que cuida das categorias.
from src.model.categoria_model import Categoria

# Classe que cria a tela de categorias do usuário.
class CategoriaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        # Guarda a página do aplicativo.
        self.pagina = pagina

        # Define o endereço dessa tela.
        self.route = "/categoria"

        # Define a cor de fundo da tela.
        self.bgcolor = "#FFEEFA"

        # Coloca os itens no centro.
        self.horizontal_alignment = "center"

        # Pega as informações do usuário que está conectado.
        dados_usuario = pagina.session.store.get("usuario_logado")

        # Guarda o número do usuário.
        self.login = dados_usuario.get("id_usuario")

        # Cria o título da tela.
        titulo = ft.Text(
            value="Categoria",
            size=40,
            font_family="Georgia",
            weight=ft.FontWeight.BOLD,
            color="#7A0047"
        )

        # Coloca duas linhas ao lado do título.
        titulo_com_linhas = ft.Row(
            alignment="center",
            vertical_alignment="center", 
            controls=[
                ft.Container(expand=True, height=1.5, bgcolor="#7A0047"),
                ft.Container(content=titulo),
                ft.Container(expand=True, height=1.5, bgcolor="#7A0047")
            ]
        )

        # Cria um campo para escrever o nome da nova categoria.
        self.texto_cadastrar = ft.TextField(
            label="Nova Categoria",
            border_color="#9E6084",
            border_radius=10,
            border_width=2.5,
            margin=10
        )

        # Cria o botão para salvar a categoria.
        botao_salvar = ft.Button(
            content="Salvar",
            color="#7A0047",
            bgcolor="#FFEEFA",
            width=100,

            # Chama a função de cadastro quando clicar no botão.
            on_click=self.cadastrar_categoria
        )

        # Coloca o campo de texto e o botão lado a lado.
        linha_cadastrar = ft.Row(controls=[self.texto_cadastrar, botao_salvar], width=450)

        # Cria uma caixa para organizar a parte de cima da tela.
        container_cima = ft.Container(
            content=ft.Column(
                controls=[linha_cadastrar],
                alignment="center",
                horizontal_alignment="center"
            ),
            width=5000
        )

        # Cria o título da parte que mostra as categorias já cadastradas.
        subtitulo_existente = ft.Text(
            value="Categorias Existentes",
            size=25,
            font_family="Georgia",
            weight=ft.FontWeight.BOLD,
            color="#7A0047"
        )

        # Cria uma coluna vazia para colocar as categorias depois.
        # Ela será preenchida quando clicar em Salvar.
        self.coluna_categorias = ft.Column(horizontal_alignment="center")

        # Cria uma caixa para mostrar as categorias cadastradas.
        container_baixo = ft.Container(
            content=ft.Column(
                controls=[subtitulo_existente, self.coluna_categorias],
                alignment="center",
                horizontal_alignment="center"
            )
        )

        # Não carrega as categorias automaticamente ao abrir a tela.
        # Elas aparecem depois que uma nova categoria é cadastrada.

        # Coloca todos os elementos na tela.
        self.controls = [
            titulo_com_linhas,
            container_cima,
            container_baixo,
        ]

    # Função que cadastra uma nova categoria.
    def cadastrar_categoria(self, e):  # Adicionado o parâmetro 'e'

        # Pega o nome escrito e tira os espaços do começo e do final.
        nome_categoria = self.texto_cadastrar.value.strip()

        # Verifica se o campo está vazio.
        if not nome_categoria:

            # Mostra uma mensagem pedindo para digitar o nome.
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Digite o nome da categoria!"), bgcolor="#e0101f")
            )
            return

        # Envia o nome da categoria e o número do usuário para salvar.
        resultado = Categoria().adicionar(nome_categoria=nome_categoria, id_usuario=self.login)

        # Verifica se a categoria foi cadastrada.
        if resultado:

            # Mostra uma mensagem avisando que deu tudo certo.
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Cadastro efetuado com sucesso!"), bgcolor="#21a517")
            )
        else:

            # Mostra uma mensagem avisando que aconteceu um erro.
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o administrador"), bgcolor="#e0101f")
            )

        # Limpa o campo onde o nome foi escrito.
        self.texto_cadastrar.value = ""

        # Atualiza a lista para mostrar as categorias.
        self.atualizar_lista()

    # Função que mostra todas as categorias cadastradas.
    def atualizar_lista(self):

        # Busca as categorias do usuário.
        categorias = Categoria().recuperar(self.login)

        # Limpa a lista antes de colocar as categorias novamente.
        self.coluna_categorias.controls.clear()

        # Passa por todas as categorias encontradas.
        for categoria in categorias:

            # Pega o número da categoria.
            id_categoria = categoria.get("id_categoria")

            # Pega o nome da categoria.
            nome_categoria = categoria.get("nome")  # Corrigido de "tipo" para "nome"

            # Cria um botão com o desenho de uma lixeira para excluir a categoria.
            botao_excluir = ft.FloatingActionButton(
                icon=ft.Icon(icon=ft.Icons.DELETE_OUTLINE, color="#7A0047"),
                bgcolor="#FFEEFA",
                width=35,
                height=30,

                # Chama a função de excluir quando clicar no botão.
                on_click=self.excluir,

                # Guarda o número da categoria no botão.
                data=id_categoria  # Usando 'data' em vez de 'key'
            )

            # Cria um campo para mostrar o nome da categoria.
            campo_tipo = ft.TextField(
                value=nome_categoria,
                border_color="#9E6084",
                border_radius=10,
                border_width=2.5,
                text_align="center",

                # Impede que o nome seja editado.
                read_only=True
            )

            # Coloca o nome e o botão de excluir lado a lado.
            linha = ft.Row(
                controls=[campo_tipo, botao_excluir],
                alignment=ft.MainAxisAlignment.CENTER
            )

            # Adiciona essa categoria na lista da tela.
            self.coluna_categorias.controls.append(linha)

        # Atualiza a tela para mostrar as mudanças.
        self.pagina.update()

    # Função que exclui uma categoria.
    def excluir(self, e):

        # Pega o número da categoria que foi escolhida para excluir.
        id_categoria = e.control.data  # Recuperando pelo 'data'

        # Envia o número para apagar a categoria do banco de dados.
        Categoria().excluir(id_categoria)

        # Atualiza a lista para mostrar as categorias restantes.
        self.atualizar_lista()
import flet as ft
from src.model.categoria_model import Categoria

class CategoriaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/categoria"
        self.bgcolor = "#FFEEFA"
        self.horizontal_alignment = "center"
        dados_usuario = pagina.session.store.get("usuario_logado")
        self.login = dados_usuario.get("id_usuario")
        
        titulo = ft.Text(
            value="Categoria",
            size=40,
            font_family="Georgia",
            weight=ft.FontWeight.BOLD,
            color="#7A0047"
        )
        
        titulo_com_linhas = ft.Row(
            alignment="center",
            vertical_alignment="center", 
            controls=[
                ft.Container(expand=True, height=1.5, bgcolor="#7A0047"),
                ft.Container(content=titulo),
                ft.Container(expand=True, height=1.5, bgcolor="#7A0047")
            ]
        )

        self.texto_cadastrar = ft.TextField(
            label="Nova Categoria",
            border_color="#9E6084",
            border_radius=10,
            border_width=2.5,
            margin=10
        )

        botao_salvar = ft.Button(
            content="Salvar",
            color="#7A0047",
            bgcolor="#FFEEFA",
            width=100,
            on_click=self.cadastrar_categoria
        )

        linha_cadastrar = ft.Row(controls=[self.texto_cadastrar, botao_salvar], width=450)

        container_cima = ft.Container(
            content=ft.Column(
                controls=[linha_cadastrar],
                alignment="center",
                horizontal_alignment="center"
            ),
            width=5000
        )
                                                                  
        subtitulo_existente = ft.Text(
            value="Categorias Existentes",
            size=25,
            font_family="Georgia",
            weight=ft.FontWeight.BOLD,
            color="#7A0047"
        )

        # Criamos a coluna vazia; ela só será preenchida ao clicar em Salvar
        self.coluna_categorias = ft.Column(horizontal_alignment="center")

        container_baixo = ft.Container(
            content=ft.Column(
                controls=[subtitulo_existente, self.coluna_categorias],
                alignment="center",
                horizontal_alignment="center"
            )
        )

        # REMOVIDO: self.atualizar_lista() daqui para não carregar ao abrir a tela

        self.controls = [
            titulo_com_linhas,
            container_cima,
            container_baixo,
        ]

    def cadastrar_categoria(self, e):  # Adicionado o parâmetro 'e'
        nome_categoria = self.texto_cadastrar.value.strip()

        if not nome_categoria:
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Digite o nome da categoria!"), bgcolor="#e0101f")
            )
            return

        resultado = Categoria().adicionar(nome_categoria=nome_categoria, id_usuario=self.login)

        if resultado:
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Cadastro efetuado com sucesso!"), bgcolor="#21a517")
            )
        else:
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o administrador"), bgcolor="#e0101f")
            )

        self.texto_cadastrar.value = ""
        self.atualizar_lista()
         
    def atualizar_lista(self):
        categorias = Categoria().recuperar(self.login)
        self.coluna_categorias.controls.clear()

        for categoria in categorias:
            id_categoria = categoria.get("id_categoria")
            nome_categoria = categoria.get("nome")  # Corrigido de "tipo" para "nome"

            botao_excluir = ft.FloatingActionButton(
                icon=ft.Icon(icon=ft.Icons.DELETE_OUTLINE, color="#7A0047"),
                bgcolor="#FFEEFA",
                width=35,
                height=30,
                on_click=self.excluir,
                data=id_categoria  # Usando 'data' em vez de 'key'
            )

            campo_tipo = ft.TextField(
                value=nome_categoria,
                border_color="#9E6084",
                border_radius=10,
                border_width=2.5,
                text_align="center",
                read_only=True
            )

            linha = ft.Row(
                controls=[campo_tipo, botao_excluir],
                alignment=ft.MainAxisAlignment.CENTER
            )
            self.coluna_categorias.controls.append(linha)

        self.pagina.update()

    def excluir(self, e):
        id_categoria = e.control.data  # Recuperando pelo 'data'
        Categoria().excluir(id_categoria)
        self.atualizar_lista()
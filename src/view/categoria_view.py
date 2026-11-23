import flet as ft
from src.model.categoria_model import Categoria
from src.model.usuario_model import Usuario
class CategoriaUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/categoria"
        self.bgcolor ="#FFEEFA"
        self.horizontal_alignment ="center"
        self.vertical_alignment = "center"

        
        dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("id_usuario")
        
        titulo = ft.Text(value="Página Categoria",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")
        self.campo_nome_categoria = ft.TextField(label=" Nome da Categoria",
                                            border_color="#9E6084",
                                            width= 250)
        botao_cadastrar = ft.Button(content="Incluir",
                                    bgcolor="#FFEEFA",
                                    color="#7A0047",
                                    on_click=self.cadastrar_categoria,
                                    width=250)
        self.lista_categorias = []
        titulo_lista = ft.Text(value = "Categorias Cadastradas",
                               size = 15,
                            font_family="Georgia",
                             weight=ft.FontWeight.BOLD,
                            color="#7A0047")
        coluna_lista_categorias = ft.Column(controls=self.lista_categorias)
        
        self.controls =[titulo,
                        self.campo_nome_categoria,
                        botao_cadastrar,
                        titulo_lista,
                        coluna_lista_categorias]
    def cadastrar_categoria(self):
        nome_categoria = self.campo_nome_categoria.value

        resultado = Categoria().adicionar(nome_categoria, self.id_usuario)
        if resultado:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro efeituado com sucesso!"), bgcolor="#ceffcb"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o adiministrador"), bgcolor="#ffa0a6"))
            self.atualizar_lista_categoria()
    def atualizar_lista_categoria(self):
        categorias = Categoria().resuperar(self.id_usuario)

        for categoria in categorias:
            nome_categoria = categoria.get("nome")
            texto = ft.Text(value=nome_categoria)
            linha_categoria = ft.Row(controls=[texto,ft.IconButton(icon=ft.Icons.DELETE,key= categoria.get('id_categoria'),on_click=self.excluir_categoria)], alignment = 'Center')
            self.lista_categorias.append(linha_categoria)
            self.lista_categorias.append(texto)
        self.page.update()
    
    def excluir_categoria(botao_que_chamou):
        id_categoria = botao_que_chamou.control.key
        Categoria().excluir()
        self.atualizar_lista_categorias()
    
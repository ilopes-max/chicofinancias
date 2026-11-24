import flet as ft
from src.model.despesas_model import Despesa
from datetime import datetime
from src.model.categoria_model import Categoria
class AddDespesaUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/add_despesas"
        self.bgcolor ="#FFEEFA"
        self.horizontal_alignment ="center"
        dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("id_usuario")
        


        titulo = ft.Text(value="Adicionar Despesas",
                        size = 40,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")


        titulo_com_linhas = ft.Row(alignment="center",
                                           vertical_alignment="center", 
                                           controls=[ft.Container(expand=True,
                                                                  height=1.5,
                                                                  bgcolor="#7A0047"),
                                                                  ft.Container(content=titulo),
                                                                  ft.Container(expand=True,
                                                                               height=1.5,
                                                                               bgcolor="#7A0047")],
                                                                               margin=ft.Margin.only(bottom=60))


        self.descricao = ft.TextField(label="Descrição",
                                border_color="#9E6084",
                                border_width=2.5,
                                margin=10,
                                width=550)


        self.valor = ft.TextField(label="Valor",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10,
                                width=550)


        self.data = ft.TextField(label="Data",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10,
                                width=550)
        opcoes_cat = []
        categorias = Categoria.recuperar(self.id_usuario)


        for categoria in categorias:
            opcao = ft.DropdownOption(key=categoria.get("id_categoria"),
                                      text= categoria.get("nome"))


            opcoes_cat.append(opcao)
        self.categoria = ft.Dropdown(label="categoria",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10,
                                width=550,
                                options= opcoes_cat)
        botao_add = ft.Button(content="Adicionar",
                      color="#7A0047",
                      bgcolor="#FFEEFA",
                      width=200,
                      on_click=self.add)
        self.controls =[titulo_com_linhas,
                        self.descricao,
                        self.valor,
                        self.data,
                        self.categoria,
                        botao_add]
    def add(self, e):  # Adicione o 'e' aqui
        valor_descricao = self.descricao.value
        valor_valor = self.valor.value
        valor_data = self.data.value
        data_convertida = datetime.strptime(valor_data, "%d/%m/%Y").date()
        id_categoria = self.categoria.value

        # Verifique no seu despesas_model.py se ele espera self.id_usuario ou self.login
        resultado = Despesa().incluir(self.id_usuario, id_categoria, valor_descricao, valor_valor, data_convertida)

        if resultado:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro efetuado com sucesso!"), bgcolor="#21a517"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o administrador"), bgcolor="#e0101f"))

        self.descricao.value = ""
        self.valor.value = ""
        self.data.value = ""
        self.categoria.value = None  # Limpa a seleção sem apagar o Dropdown
        self.pagina.update()

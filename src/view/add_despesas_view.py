# Importa o Flet para criar a tela do aplicativo.
import flet as ft

# Importa a classe que cuida das despesas.
from src.model.despesas_model import Despesa

# Importa ferramentas para trabalhar com datas.
from datetime import datetime

# Importa a classe que cuida das categorias.
from src.model.categoria_model import Categoria

# Classe que cria a tela de adicionar despesas.
class AddDespesaUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()

        # Guarda a página do aplicativo.
        self.pagina = pagina

        # Define o endereço dessa tela.
        self.route = "/add_despesas"

        # Define a cor de fundo da tela.
        self.bgcolor ="#FFEEFA"

        # Deixa os itens da tela no centro.
        self.horizontal_alignment ="center"

        # Pega as informações do usuário que está conectado.
        dados_usuario = pagina.session.store.get("usuario_logado")

        # Guarda o número do usuário.
        self.id_usuario = dados_usuario.get("id_usuario")


        # Cria o título da tela.
        titulo = ft.Text(value="Adicionar Despesas",
                        size = 40,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")

        # Coloca duas linhas ao lado do título.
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

        # Cria um campo para escrever a descrição da despesa.
        self.descricao = ft.TextField(label="Descrição",
                                border_color="#9E6084",
                                border_width=2.5,
                                margin=10,
                                width=550)

        # Cria um campo para escrever o valor da despesa.
        self.valor = ft.TextField(label="Valor",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10,
                                width=550)

        # Cria um campo para colocar a data da despesa.
        self.data = ft.TextField(label="Data",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10,
                                width=550)

        # Cria uma lista vazia para guardar as categorias.
        opcoes_cat = []

        # Busca as categorias que pertencem ao usuário.
        categorias = Categoria.recuperar(self.id_usuario)

        # Passa por todas as categorias encontradas.
        for categoria in categorias:

            # Cria uma opção para cada categoria.
            opcao = ft.DropdownOption(key=categoria.get("id_categoria"),
                                      text= categoria.get("nome"))

            # Adiciona a categoria na lista.
            opcoes_cat.append(opcao)

        # Cria uma caixa para escolher a categoria da despesa.
        self.categoria = ft.Dropdown(label="categoria",
                                border_color="#9E6084",
                                border_radius=10,
                                border_width=2.5,
                                margin=10,
                                width=550,
                                options= opcoes_cat)

        # Cria o botão para adicionar a despesa.
        botao_add = ft.Button(content="Adicionar",
                      color="#7A0047",
                      bgcolor="#FFEEFA",
                      width=200,

                      # Chama a função add quando o botão for clicado.
                      on_click=self.add)

        # Coloca todos os itens na tela.
        self.controls =[titulo_com_linhas,
                        self.descricao,
                        self.valor,
                        self.data,
                        self.categoria,
                        botao_add]

    # Função que adiciona a despesa quando o botão é clicado.
    def add(self, e):  # Adicione o 'e' aqui

        # Pega o texto escrito na descrição.
        valor_descricao = self.descricao.value

        # Pega o valor da despesa.
        valor_valor = self.valor.value

        # Pega a data escrita pelo usuário.
        valor_data = self.data.value

        # Transforma a data em um formato que o programa consegue usar.
        data_convertida = datetime.strptime(valor_data, "%d/%m/%Y").date()

        # Pega a categoria escolhida.
        id_categoria = self.categoria.value

        # Envia as informações para salvar a despesa no banco de dados.
        resultado = Despesa().incluir(self.id_usuario, id_categoria, valor_descricao, valor_valor, data_convertida)

        # Verifica se a despesa foi cadastrada.
        if resultado:

            # Mostra uma mensagem avisando que deu tudo certo.
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro efetuado com sucesso!"), bgcolor="#21a517"))
        else:

            # Mostra uma mensagem avisando que aconteceu um erro.
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o administrador"), bgcolor="#e0101f"))

        # Limpa o campo da descrição.
        self.descricao.value = ""

        # Limpa o campo do valor.
        self.valor.value = ""

        # Limpa o campo da data.
        self.data.value = ""

        # Limpa a categoria que foi escolhida.
        self.categoria.value = None  # Limpa a seleção sem apagar o Dropdown

        # Atualiza a tela para mostrar as mudanças.
        self.pagina.update()
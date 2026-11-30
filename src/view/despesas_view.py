# Importa a biblioteca Flet, que ajuda a criar telas e botões para o programa.
import flet as ft

# Importa a classe Despesa, que é responsável por buscar e excluir as despesas.
from src.model.despesas_model import Despesa


# Cria uma classe chamada DespesaUsuarioView.
# Ela é responsável por montar a tela onde o usuário consegue ver suas despesas.
class DespesaUsuarioView(ft.View):

    # Essa função é executada quando a tela é criada.
    # O pagina é a página onde todas as coisas vão aparecer.
    def __init__(self,pagina:ft.Page):
        # Chama a função original da classe View para preparar a tela.
        super().__init__()

        # Guarda a página dentro de self.pagina para podermos usá-la em outras partes do código.
        self.pagina = pagina

        # Define o endereço dessa tela dentro do programa.
        self.route = "/despesas"

        # Escolhe a cor de fundo da tela (um rosa bem clarinho).
        self.bgcolor ="#FFEEFA"

        # Faz com que os elementos da tela fiquem alinhados no centro.
        self.horizontal_alignment ="center"

        # Pega as informações do usuário que está conectado no momento.
        dados_usuario = pagina.session.store.get("usuario_logado")

        # Guarda o número de identificação do usuário que está conectado.
        # Assim, sabemos de quem são as despesas que vamos mostrar.
        self.login = dados_usuario.get("id_usuario")



        # Cria o título que vai aparecer na parte de cima da tela.
        titulo = ft.Text(value="Despesas",

                        # Define o tamanho das letras.
                        size = 40,

                        # Escolhe o estilo da letra.
                        font_family="Georgia",

                        # Deixa as letras em negrito.
                        weight=ft.FontWeight.BOLD,

                        # Escolhe a cor do título.
                        color="#7A0047")


        # Cria uma linha que vai ficar ao redor do título.
        # É como se fossem dois risquinhos decorando a palavra Despesas.
        titulo_com_linhas = ft.Row(alignment="center",

                                                   # Alinha tudo no centro, na vertical.
                                                   vertical_alignment="center", 

                                                   # Aqui ficam os três elementos:
                                                   # uma linha, o título e outra linha.
                                                   controls=[ft.Container(expand=True,

                                                                          # Define a altura da primeira linha.
                                                                          height=1.5,

                                                                          # Define a cor da primeira linha.
                                                                          bgcolor="#7A0047"),

                                                                          # Coloca o título no meio.
                                                                          ft.Container(content=titulo),

                                                                          # Cria a segunda linha.
                                                                          ft.Container(expand=True,

                                                                                       # Define a altura da segunda linha.
                                                                                       height=1.5,

                                                                                       # Define a cor da segunda linha.
                                                                                       bgcolor="#7A0047")])


        # Cria uma lista vazia.
        # É nela que vamos guardar todas as despesas que aparecerão na tabela.
        self.lista_despesas = []

        # Pegar todas as despesas, passar por cada uma delas
        # e criar uma linha para cada despesa na lista.
        # (A lista será preenchida mais abaixo, na função atualizar_despesas).


        # Cria uma tabela para mostrar as despesas do usuário.
        tabela_despesas = ft.DataTable(columns=[

                                                # Primeira coluna: mostra a categoria da despesa.
                                                ft.DataColumn(ft.Text(value="Categoria",size=20,font_family="Georgia",weight=ft.FontWeight.BOLD,color="#7A0047")),

                                                # Segunda coluna: mostra a descrição da despesa.
                                                ft.DataColumn(ft.Text(value="Descrição",size=20,font_family="Georgia",weight=ft.FontWeight.BOLD,color="#7A0047")),

                                                # Terceira coluna: mostra o valor que foi gasto.
                                                ft.DataColumn(ft.Text(value="Valor",size=20,font_family="Georgia",weight=ft.FontWeight.BOLD,color="#7A0047")),

                                                # Quarta coluna: mostra o dia em que a despesa aconteceu.
                                                ft.DataColumn(ft.Text(value="Data",size=20,font_family="Georgia",weight=ft.FontWeight.BOLD,color="#7A0047")),

                                                # Quinta coluna: mostra o botão para excluir uma despesa.
                                                ft.DataColumn(ft.Text(value="Excluir",size=20,font_family="Georgia",weight=ft.FontWeight.BOLD,color="#7A0047"))],

                                                # Coloca as linhas das despesas dentro da tabela.
                                                rows=self.lista_despesas)


        # Chama a função que busca as despesas e coloca cada uma na tabela.
        self.atualizar_despesas()

        # Define o que vai aparecer na tela:
        # primeiro o título e depois a tabela de despesas.
        self.controls =[titulo_com_linhas,
                        tabela_despesas]




    # Essa função serve para atualizar a lista de despesas.
    # É como pegar uma lista de compras e conferir tudo o que está escrito nela.
    def atualizar_despesas(self):

        # Busca todas as despesas que pertencem ao usuário conectado.
        # O self.login serve para encontrar somente as despesas dessa pessoa.
        despesas = Despesa.recuperar_todos(self.login)

        # Limpa a lista antiga para não repetir as despesas.
        self.lista_despesas.clear()

        # Passa por cada despesa que foi encontrada.
        # É como olhar uma por uma as coisas que estão dentro de uma caixa.
        for despesa in despesas:

            # Cria uma nova linha na tabela para mostrar uma despesa.
            linha = ft.DataRow(cells=[

                                    # Mostra o nome da categoria da despesa.
                                    # str transforma a informação em texto.
                                    ft.DataCell(ft.Text(str(despesa.get("nome")),size=17,font_family="Georgia")),

                                    # Mostra a descrição da despesa.
                                    ft.DataCell(ft.Text(str(despesa.get("descricao")),size=17,font_family="Georgia")),

                                    # Mostra quanto dinheiro foi gasto.
                                    ft.DataCell(ft.Text(str(despesa.get("valor")),size=17,)),

                                    # Mostra a data em que a despesa aconteceu.
                                    ft.DataCell(ft.Text(str(despesa.get("dt_despesa")),size=17)),

                                    # Cria um botão com o desenho de uma lixeira.
                                    # Quando alguém clicar nele, a função excluir_despesa será chamada.
                                    ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE,

                                                              # Guarda o número de identificação da despesa.
                                                              # Assim, sabemos qual despesa precisa ser apagada.
                                                              key=despesa.get("id_despesas"),

                                                              # Diz o que o programa deve fazer quando o botão for clicado.
                                                              on_click = self.excluir_despesa))]
                                                              )


            # Coloca a linha que acabamos de criar dentro da lista de despesas.
            self.lista_despesas.append(linha)


        # Atualiza a página para mostrar as mudanças na tela.
        # É como apertar um botão de atualizar para ver as informações novas.
        self.pagina.update()


    # Essa função é chamada quando o usuário clica no botão da lixeira.
    # Ela serve para apagar uma despesa.
    def excluir_despesa(self,botao):

        # Pega o número de identificação da despesa que queremos excluir.
        # O botao.control.key guarda esse número.
        id_despesas= botao.control.key

        # Chama a função excluir da classe Despesa.
        # Ela vai apagar do banco de dados a despesa que tem esse número.
        Despesa.excluir(id_despesas)

        # Depois de apagar, atualiza a tabela para mostrar a lista sem a despesa excluída.
        self.atualizar_despesas()
# Importa a biblioteca Flet, que usamos para criar as telas e os botões do programa.
import flet as ft

# Importa a tela de cadastro de usuários.
from src.view.cadastro_usuario_view import CadastroUsuarioView

# Importa a tela onde o usuário coloca seu login e sua senha.
from src.view.login_usuario_view import LoginUsuarioView

# Importa a tela principal, que recebe o usuário depois que ele faz login.
from src.view.principal_usuario_view import PrincipalUsuarioView

# Importa a tela onde podemos adicionar novas despesas.
from src.view.add_despesas_view import AddDespesaUsuarioView

# Importa a tela que mostra todas as despesas cadastradas.
from src.view.despesas_view import DespesaUsuarioView

# Importa a tela que mostra as despesas separadas por categoria.
from src.view.despesa_categoria_view import DespesaCategoriaUsuarioView

# Importa a tela que mostra as categorias.
from src.view.categoria_view import CategoriaUsuarioView


# Essa é a função principal do programa.
# É aqui que começamos a organizar as telas e a navegação.
# O pagina representa a janela onde tudo vai aparecer.
def main(pagina:ft.Page):


    # Cria uma função para descobrir qual botão da barra de navegação foi clicado.
    # É como um mapa que mostra para onde devemos ir quando clicamos em cada botão.
    def navegacao(componente):

        # Descobre qual botão foi selecionado.
        # Cada botão tem um número, começando pelo zero.
        item_clicado = componente.control.selected_index

        # Se o número do botão for 0, vai para a tela principal.
        if item_clicado == 0 :
            pagina.navigate("/principal")

        # Se o número do botão for 1, vai para a tela de categorias.
        elif item_clicado == 1 :
                pagina.navigate("/categoria")

        # Se o número do botão for 2, vai para a tela de adicionar despesas.
        elif item_clicado == 2:
            pagina.navigate("/add_despesas")

        # Se o número do botão for 3, vai para a tela que mostra as despesas.
        elif item_clicado == 3:
            pagina.navigate("/despesas")

        # Se o número do botão for 4, vai para a tela de despesas por categoria.
        elif item_clicado == 4:
            pagina.navigate("/despesas_categoria")

        # Se o número do botão for 5, vai para a tela de login.
        # Isso funciona como o botão de sair da conta.
        elif item_clicado == 5:
            pagina.navigate("/login")




    # Cria a barra de navegação que aparece na parte de baixo das telas.
    # Ela funciona como um menu para passear pelas partes do programa.
    barra_navegacao = ft.NavigationBar(destinations=[

                                        # Primeiro botão: tem um desenho de casinha e leva à tela principal.
                                        ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Principal"),

                                        # Segundo botão: tem um desenho de lista e leva às categorias.
                                        ft.NavigationBarDestination(icon=ft.Icons.FORMAT_LIST_BULLETED_OUTLINED, label="Categoria"),

                                        # Terceiro botão: tem um carrinho com sinal de mais e serve para adicionar despesas.
                                        ft.NavigationBarDestination(icon=ft.Icons.ADD_SHOPPING_CART, label="Adicionar Despesas"),

                                        # Quarto botão: tem um desenho de dinheiro e mostra as despesas.
                                        ft.NavigationBarDestination(icon=ft.Icons.ATTACH_MONEY, label="Despesas"),

                                        # Quinto botão: tem um desenho de documento e mostra as despesas por categoria.
                                        ft.NavigationBarDestination(icon=ft.Icons.FEED_OUTLINED, label="Despesas por Categoria"),

                                        # Sexto botão: tem um desenho de saída e serve para voltar à tela de login.
                                        ft.NavigationBarDestination(icon=ft.CupertinoIcons.SQUARE_ARROW_RIGHT, label="Sair"),],

                                        # Quando alguém clicar em um dos botões, chama a função navegacao.
                                        on_change=navegacao)


    # Aqui temos alguns espaços vazios no código original.
    # Eles não fazem nada, apenas separam as partes para deixar o código organizado.








    # Cria uma função que escolhe qual tela deve aparecer.
    # É como um porteiro que olha o endereço e decide qual porta abrir.
    def roteamento(e=None):

        # Limpa as telas que estavam abertas anteriormente.
        # Assim, não ficam várias telas antigas misturadas.
        pagina.views.clear()

        # Verifica se o endereço atual é o endereço da tela de cadastro.
        if pagina.route == "/cadastro":

            # Cria a tela de cadastro de usuário.
            tela_cadastro_usuario = CadastroUsuarioView(pagina)

            # Cria uma tela de login.
            tela_login_usuario = LoginUsuarioView(pagina)

            # Coloca a tela de cadastro na lista de telas que serão mostradas.
            pagina.views.append(tela_cadastro_usuario)

        # Se o endereço for /login, entra nessa parte.
        elif pagina.route == "/login":

            # Cria a tela de login.
            tela_login_usuario = LoginUsuarioView(pagina)

            # Coloca a tela de login na página para que ela apareça.
            pagina.views.append(tela_login_usuario)

        # Se o endereço for /principal, entra nessa parte.
        elif pagina.route == "/principal":

            # Cria a tela principal do usuário.
            tela_principal_usuario = PrincipalUsuarioView(pagina)

            # Coloca a barra de navegação na tela principal.
            tela_principal_usuario.navigation_bar = barra_navegacao

            # Coloca a tela principal na lista de telas que serão mostradas.
            pagina.views.append(tela_principal_usuario)

        # Se o endereço for /add_despesas, entra nessa parte.
        elif pagina.route == "/add_despesas":

            # Cria a tela de adicionar despesas.
            tela_add_despesas = AddDespesaUsuarioView(pagina)

            # Coloca a barra de navegação nessa tela.
            tela_add_despesas.navigation_bar = barra_navegacao

            # Adiciona a tela à página.
            pagina.views.append(tela_add_despesas)

        # Se o endereço for /despesas, entra nessa parte.
        elif pagina.route == "/despesas":

            # Cria a tela que mostra todas as despesas.
            tela_despesas = DespesaUsuarioView(pagina)

            # Coloca a barra de navegação nessa tela.
            tela_despesas.navigation_bar = barra_navegacao

            # Adiciona a tela à página.
            pagina.views.append(tela_despesas)

        # Se o endereço for /despesas_categoria, entra nessa parte.
        elif pagina.route == "/despesas_categoria":

            # Cria a tela que mostra as despesas separadas por categoria.
            tela_categoria_despesa = DespesaCategoriaUsuarioView(pagina)

            # Coloca a barra de navegação nessa tela.
            tela_categoria_despesa.navigation_bar = barra_navegacao

            # Adiciona a tela à página.
            pagina.views.append(tela_categoria_despesa)

        # Se o endereço for /categoria, entra nessa parte.
        elif pagina.route == "/categoria":

            # Cria a tela de categorias.
            tela_categoria = CategoriaUsuarioView(pagina)

            # Coloca a barra de navegação nessa tela.
            tela_categoria.navigation_bar = barra_navegacao

            # Adiciona a tela à página.
            pagina.views.append(tela_categoria)


        # Atualiza a página para mostrar a tela escolhida.
        pagina.update()

    # Diz ao programa que, sempre que o endereço da página mudar,
    # ele deve chamar a função roteamento para escolher a nova tela.
    pagina.on_route_change = roteamento

    # Chama a função roteamento pela primeira vez para preparar a tela.
    roteamento()

    # Manda o programa abrir primeiro a tela de login.
    pagina.navigate("/login")


# Inicia o programa Flet e chama a função main.
# É como apertar o botão de ligar do nosso programa!
ft.run(main)
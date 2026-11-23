import flet as ft
from datetime import datetime
from src.model.categoria_model import Categoria
from model.despesas_model import Despesa
from src.model.usuario_model import Usuario
from model.categoria_model import Categoria


class AddDespesaUsuarioView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()
        
        self.pagina = pagina
        self.route = "/add_despesas"
        self.bgcolor ="#FFEEFA"
        self.horizontal_alignment ="center"
        
        self.vertical_alignment = "center"
        dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("id_usuario")


        titulo = ft.Text(value="Página Adicionar Despesas",
                        size = 25,
                        font_family="Georgia",
                        weight=ft.FontWeight.BOLD,
                        color="#7A0047")
        
        self.campo_descricao = ft.TextField(label="Descrição")
        self.campo_valor = ft.TextField(label="Valor",
                                   keyboard_type= ft.KeyboardType.NUMBER)
        self.campo_data = ft.TextField(label="Data",
                                  keyboard_type= ft.KeyBoardType.DATATIME)
        categorias = Categoria().recuperar(self.id_usuario)
        opcoes=[]
        for categoria in categorias:
            opcoes.append(ft.DropdownOption(key=categoria.get('id_categoria'),text=categoria,))
        
        self.campo_categoria = ft.Dropdown()
        botao_cadastrar = ft.Button(content="Cadastrar", on_click=self.incluir)
        self.controls =[titulo, self.campo_descricao, self.campo_valor,self.campo_data,self.campo_categoria, botao_cadastrar]
    def incluir(self):
        valor= self.campo_valor.value
        data= self.campo_data.value
        descricao= self.campo_descricao.value
        categoria= self.campo_categoria.value


        try:
            data = datetime.strptime(data, "%d/%m/%Y").date()
        except ValueError:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Data inválida! Digite no formato DD/MM/AAAA"),
                    bgcolor="#ca000d"
                )
            )
            return


        #enviando para o banco de dados
        
        resultado = Despesa().incluir(categoria, valor, data, descricao, self.dados_usuario)




        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro da Despesa efeituado com sucesso!"), bgcolor="#044e00"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o adiministrador"), bgcolor="#ca000d"))

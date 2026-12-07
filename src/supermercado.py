from arquivo import ArquivoTexto
from carrinho import Carrinho
from cliente import CadastroClientes, Cliente, limpar_nome, validar_cpf, validar_telefone
from empresa import EMPRESA
from gerar_qrcode import GeradorQRCode
from nota_fiscal import NotaFiscal
from pagamento import PagamentoCartao, PagamentoDinheiro, PagamentoPix
from produto import CatalogoProdutos, Produto, converter_preco, validar_descricao, validar_nome_produto
from terminal import confirmar, ler_inteiro


# POO: ABSTRAÇÃO + POLIMORFISMO -> usa os objetos pela interface; em pagar() chama pagamento.processar() sem saber qual é o tipo
# O sistema do caixa: TEM catálogo, cadastro de clientes, carrinho e formas de pagamento
class Supermercado:
    # Monta todas as partes do sistema (composição)
    def __init__(self, pasta_dados, pasta_qrcodes):
        self.catalogo = CatalogoProdutos(ArquivoTexto(pasta_dados / "produtos.txt"))
        self.cadastro = CadastroClientes(ArquivoTexto(pasta_dados / "clientes.txt"))
        self.carrinho = Carrinho()
        gerador = GeradorQRCode(pasta_qrcodes)
        self.pagamentos = [
            PagamentoDinheiro(),
            PagamentoPix(EMPRESA, gerador),
            PagamentoCartao(),
        ]

    # ---------- menus ----------

    # Menu principal: escolhe entre cliente, administrador ou sair
    def executar(self):
        while True:
            print("\nSistema de Supermercado")
            print("1 - Cliente\n2 - Administrador\n3 - Sair")
            escolha = input("Escolha seu perfil: ").strip()
            if escolha == "1":
                self.menu_cliente()
            elif escolha == "2":
                self.menu_administrador()
            elif escolha == "3":
                print("Sistema encerrado")
                return
            else:
                print("Opção inválida!")

    # Menu do cliente: ver produtos, montar carrinho e pagar
    def menu_cliente(self):
        while True:
            print("\nMenu do cliente")
            print("1 - Listar produtos\n2 - Escolher produto\n3 - Pagar\n4 - Voltar")
            escolha = input("Escolha uma opção: ").strip()
            if escolha == "1":
                self.catalogo.listar()
            elif escolha == "2":
                self.escolher_produtos()
            elif escolha == "3":
                self.pagar()
            elif escolha == "4":
                return
            else:
                print("Opção inválida!")

    # Menu do administrador: cadastrar clientes e produtos
    def menu_administrador(self):
        while True:
            print("\nMenu do administrador")
            print("1 - Cadastrar cliente\n2 - Cadastrar produto\n3 - Voltar")
            escolha = input("Escolha uma opção: ").strip()
            if escolha == "1":
                self.cadastrar_cliente()
            elif escolha == "2":
                self.cadastrar_produto()
            elif escolha == "3":
                return
            else:
                print("Opção inválida!")

    # ---------- produtos ----------

    # Pede nome, descrição e preço (repetindo até serem válidos) e cadastra o produto
    def cadastrar_produto(self):
        print("\nCadastro de Produto")
        nome = input("Nome do produto: ")
        while not validar_nome_produto(nome):
            print("Nome inválido! Mínimo de 3 letras.")
            nome = input("Nome do produto: ")

        # Bloqueia produto com nome repetido antes de pedir o resto
        if self.catalogo.existe(nome):
            print("Produto já cadastrado.")
            return

        descricao = input("Descrição: ")
        while not validar_descricao(descricao):
            print("Descrição inválida! Mínimo de 5 letras.")
            descricao = input("Descrição: ")

        # Repete até o preço ser convertido sem erro
        while True:
            try:
                preco = converter_preco(input("Preço: R$ "))
            except ValueError as erro:
                print(erro)
            else:
                break

        produto = Produto(nome, descricao, preco)
        self.catalogo.cadastrar(produto)
        print("Novo produto cadastrado:", produto)

    # Deixa o cliente escolher produtos e quantidades até digitar 0
    def escolher_produtos(self):
        # Sem produtos cadastrados não dá para comprar
        if self.catalogo.esta_vazio():
            print("Nenhum produto cadastrado! Compra bloqueada.")
            return

        while True:
            print("\nProdutos disponíveis:")
            self.catalogo.listar()
            numero = ler_inteiro("Número do produto (0 para finalizar): ")
            if numero == 0:
                break

            # Número fora da lista
            produto = self.catalogo.buscar_por_numero(numero)
            if produto is None:
                print("Produto não encontrado!")
                continue

            # Pede a quantidade (mínimo 1) e coloca no carrinho
            quantidade = ler_inteiro("Quantidade: ", minimo=1)
            self.carrinho.adicionar(produto, quantidade)
            print(f"{quantidade}x {produto.nome} adicionado!")

        # Mostra como ficou o carrinho
        if not self.carrinho.esta_vazio():
            self.carrinho.exibir()

    # ---------- clientes ----------

    # Pede o CPF até ser válido
    def ler_cpf(self, mensagem):
        cpf = input(mensagem)
        while not validar_cpf(cpf):
            print("CPF inválido!")
            cpf = input(mensagem)
        return cpf

    # Cadastra um cliente (se o CPF já existir, devolve o cliente que já estava cadastrado)
    def cadastrar_cliente(self, cpf=None):
        # Só pede o CPF se ele ainda não foi informado
        if cpf is None:
            cpf = self.ler_cpf("CPF: ")

        # CPF já cadastrado: não cadastra de novo
        existente = self.cadastro.buscar_por_cpf(cpf)
        if existente is not None:
            print("Cliente já cadastrado:", existente.nome)
            return existente

        # Pede nome e telefone até serem válidos
        nome = input("Nome: ")
        while limpar_nome(nome) == "" or ";" in nome:
            print("Nome inválido!")
            nome = input("Nome: ")

        telefone = input("Telefone: ")
        while not validar_telefone(telefone):
            print("Telefone inválido! Use DDD + celular, ex.: (79) 9 8818-7373")
            telefone = input("Telefone: ")

        # Cria o cliente e salva
        cliente = Cliente(nome, telefone, cpf)
        self.cadastro.cadastrar(cliente)
        print("Cliente cadastrado com sucesso:", cliente)
        return cliente

    # Procura o cliente pelo CPF; se não achar, cadastra na hora
    def identificar_cliente(self):
        cpf = self.ler_cpf("CPF do cliente: ")
        cliente = self.cadastro.buscar_por_cpf(cpf)
        if cliente is not None:
            print("Cliente:", cliente)
            return cliente
        print("Cliente não cadastrado. Vamos cadastrar agora.")
        return self.cadastrar_cliente(cpf)

    # ---------- pagamento ----------

    # Pergunta a forma de pagamento até o usuário digitar uma que exista na lista
    def escolher_pagamento(self):
        while True:
            texto = input("Forma de pagamento (pix, cartao ou dinheiro): ").strip().lower()
            for pagamento in self.pagamentos:
                if pagamento.nome == texto:
                    return pagamento
            print("Método de pagamento inválido, tente novamente.")

    # Fecha a compra: escolhe o pagamento, identifica o cliente, paga e emite a nota fiscal
    def pagar(self):
        # Não dá para pagar um carrinho vazio
        if self.carrinho.esta_vazio():
            print("\nPagamento não realizado: Carrinho vazio.")
            return

        # Mostra o carrinho e escolhe a forma de pagamento
        self.carrinho.exibir()
        total = self.carrinho.total()
        pagamento = self.escolher_pagamento()

        # PIX sempre exige o cliente; nas outras formas, só se ele quiser CPF na nota
        cliente = None
        if pagamento.exige_cliente or confirmar("CPF na nota?"):
            cliente = self.identificar_cliente()

        # Polimorfismo: cada forma de pagamento processa do seu jeito
        resultado = pagamento.processar(total, self.carrinho, cliente)
        if not resultado.sucesso:
            print("\nPagamento não realizado:", resultado)
            return

        # Pagamento aprovado: mostra a mensagem e o comprovante (se for PIX)
        print("\n" + str(resultado))
        if resultado.comprovante is not None:
            print("Comprovante PIX:", resultado.comprovante)

        # Emite a nota fiscal e esvazia o carrinho
        nota = NotaFiscal(EMPRESA, self.carrinho.copiar_itens(), total, pagamento.nome, cliente)
        nota.imprimir()
        self.carrinho.limpar()

from arquivo import ArquivoTexto
from carrinho import Carrinho
from cliente import CadastroClientes, Cliente, limpar_nome, validar_cpf, validar_telefone
from empresa import EMPRESA
from gerar_qrcode import GeradorQRCode
from nota_fiscal import NotaFiscal
from pagamento import PagamentoCartao, PagamentoDinheiro, PagamentoPix
from produto import CatalogoProdutos, Produto, converter_preco, validar_descricao, validar_nome_produto
from terminal import confirmar, ler_inteiro

class Supermercado:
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

    def cadastrar_produto(self):
        print("\nCadastro de Produto")
        nome = input("Nome do produto: ")
        while not validar_nome_produto(nome):
            print("Nome inválido! Mínimo de 3 letras.")
            nome = input("Nome do produto: ")

        if self.catalogo.existe(nome):
            print("Produto já cadastrado.")
            return

        descricao = input("Descrição: ")
        while not validar_descricao(descricao):
            print("Descrição inválida! Mínimo de 5 letras.")
            descricao = input("Descrição: ")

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

    def escolher_produtos(self):
        if self.catalogo.esta_vazio():
            print("Nenhum produto cadastrado! Compra bloqueada.")
            return

        while True:
            print("\nProdutos disponíveis:")
            self.catalogo.listar()
            numero = ler_inteiro("Número do produto (0 para finalizar): ")
            if numero == 0:
                break

            produto = self.catalogo.buscar_por_numero(numero)
            if produto is None:
                print("Produto não encontrado!")
                continue

            quantidade = ler_inteiro("Quantidade: ", minimo=1)
            self.carrinho.adicionar(produto, quantidade)
            print(f"{quantidade}x {produto.nome} adicionado!")

        if not self.carrinho.esta_vazio():
            self.carrinho.exibir()

    def ler_cpf(self, mensagem):
        cpf = input(mensagem)
        while not validar_cpf(cpf):
            print("CPF inválido!")
            cpf = input(mensagem)
        return cpf

    def cadastrar_cliente(self, cpf=None):
        if cpf is None:
            cpf = self.ler_cpf("CPF: ")

        existente = self.cadastro.buscar_por_cpf(cpf)
        if existente is not None:
            print("Cliente já cadastrado:", existente.nome)
            return existente

        nome = input("Nome: ")
        while limpar_nome(nome) == "" or ";" in nome:
            print("Nome inválido!")
            nome = input("Nome: ")

        telefone = input("Telefone: ")
        while not validar_telefone(telefone):
            print("Telefone inválido! Use DDD + celular, ex.: (79) 9 8818-7373")
            telefone = input("Telefone: ")

        cliente = Cliente(nome, telefone, cpf)
        self.cadastro.cadastrar(cliente)
        print("Cliente cadastrado com sucesso:", cliente)
        return cliente

    def identificar_cliente(self):
        cpf = self.ler_cpf("CPF do cliente: ")
        cliente = self.cadastro.buscar_por_cpf(cpf)
        if cliente is not None:
            print("Cliente:", cliente)
            return cliente
        print("Cliente não cadastrado. Vamos cadastrar agora.")
        return self.cadastrar_cliente(cpf)

    def escolher_pagamento(self):
        while True:
            texto = input("Forma de pagamento (pix, cartao ou dinheiro): ").strip().lower()
            for pagamento in self.pagamentos:
                if pagamento.nome == texto:
                    return pagamento
            print("Método de pagamento inválido, tente novamente.")
 
    def pagar(self):
        if self.carrinho.esta_vazio():
            print("\nPagamento não realizado: Carrinho vazio.")
            return

        self.carrinho.exibir()
        total = self.carrinho.total()
        pagamento = self.escolher_pagamento()

        cliente = None
        if pagamento.exige_cliente or confirmar("CPF na nota?"):
            cliente = self.identificar_cliente()

        resultado = pagamento.processar(total, self.carrinho, cliente)
        if not resultado.sucesso:
            print("\nPagamento não realizado:", resultado)
            return
        
        print("\n" + str(resultado))
        if resultado.comprovante is not None:
            print("Comprovante PIX:", resultado.comprovante)

        nota = NotaFiscal(EMPRESA, self.carrinho.copiar_itens(), total, pagamento.nome, cliente)
        nota.imprimir()
        self.carrinho.limpar()

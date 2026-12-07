import uuid


def validar_nome_produto(nome):
    nome = nome.strip()
    return len(nome) >= 3 and ";" not in nome


def validar_descricao(descricao):
    descricao = descricao.strip()
    return len(descricao) >= 5 and ";" not in descricao


def converter_preco(texto):
    try:
        preco = float(texto.replace(",", "."))
    except ValueError:
        raise ValueError("Preço inválido! Ex.: 4.99 ou 4,99")
    if preco <= 0:
        raise ValueError("O preço precisa ser maior que zero!")
    return round(preco, 2)


class Produto:
    def __init__(self, nome, descricao, preco, codigo=None):
        if codigo is None:
            codigo = str(uuid.uuid4())
        self.codigo = codigo
        self.nome = nome
        self.descricao = descricao
        self.preco = preco

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not validar_nome_produto(valor):
            raise ValueError("Nome inválido! Mínimo de 3 letras.")
        self._nome = valor.strip()

    @property
    def descricao(self):
        return self._descricao

    @descricao.setter
    def descricao(self, valor):
        if not validar_descricao(valor):
            raise ValueError("Descrição inválida! Mínimo de 5 letras.")
        self._descricao = valor.strip()

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, valor):
        if isinstance(valor, str):
            valor = converter_preco(valor)
        if valor <= 0:
            raise ValueError("O preço precisa ser maior que zero!")
        self._preco = round(valor, 2)

    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f}"

    def para_registro(self):
        return [self.codigo, self.nome, self.descricao, str(self.preco)]


class CatalogoProdutos:
    def __init__(self, arquivo):
        self.arquivo = arquivo
        self.produtos = []
        for campos in arquivo.ler():
            if len(campos) != 4:
                continue
            try:
                self.produtos.append(Produto(campos[1], campos[2], campos[3], campos[0]))
            except ValueError as erro:
                print("Produto ignorado no arquivo:", erro)

    def esta_vazio(self):
        return len(self.produtos) == 0

    def existe(self, nome):
        for produto in self.produtos:
            if produto.nome.lower() == nome.strip().lower():
                return True
        return False

    def buscar_por_numero(self, numero):
        if numero < 1:
            return None
        try:
            return self.produtos[numero - 1]
        except IndexError:
            return None

    def listar(self):
        if self.esta_vazio():
            print("Nenhum produto cadastrado!")
            return
        numero = 1
        for produto in self.produtos:
            print(f"{numero} - {produto}")
            print(f"    {produto.descricao}")
            numero = numero + 1

    def cadastrar(self, produto):
        if self.existe(produto.nome):
            raise ValueError("Produto já cadastrado.")
        self.produtos.append(produto)
        self.salvar()

    def salvar(self):
        registros = []
        for produto in self.produtos:
            registros.append(produto.para_registro())
        self.arquivo.gravar(registros)

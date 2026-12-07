import uuid


# Nome precisa ter pelo menos 3 letras e não pode ter ";" (usado no arquivo)
def validar_nome_produto(nome):
    nome = nome.strip()
    return len(nome) >= 3 and ";" not in nome


# Descrição precisa ter pelo menos 5 letras e não pode ter ";" (usado no arquivo)
def validar_descricao(descricao):
    descricao = descricao.strip()
    return len(descricao) >= 5 and ";" not in descricao


# Converte o texto do preço em número (aceita "4,99" e "4.99"); lança erro se não der
def converter_preco(texto):
    try:
        preco = float(texto.replace(",", "."))
    except ValueError:
        raise ValueError("Preço inválido! Ex.: 4.99 ou 4,99")
    if preco <= 0:
        raise ValueError("O preço precisa ser maior que zero!")
    return round(preco, 2)


# POO: ENCAPSULAMENTO -> atributos protegidos (_nome, _descricao, _preco) acessados por @property e setters que validam os dados
# Representa um produto à venda; os setters garantem que os dados sempre são válidos
class Produto:
    # Se ninguém informar o código (produto novo), gera um código único
    def __init__(self, nome, descricao, preco, codigo=None):
        if codigo is None:
            codigo = str(uuid.uuid4())
        self.codigo = codigo
        self.nome = nome
        self.descricao = descricao
        self.preco = preco

    # Deixa LER o nome
    @property
    def nome(self):
        return self._nome

    # Valida o nome antes de guardar
    @nome.setter
    def nome(self, valor):
        if not validar_nome_produto(valor):
            raise ValueError("Nome inválido! Mínimo de 3 letras.")
        self._nome = valor.strip()

    # Deixa LER a descrição
    @property
    def descricao(self):
        return self._descricao

    # Valida a descrição antes de guardar
    @descricao.setter
    def descricao(self, valor):
        if not validar_descricao(valor):
            raise ValueError("Descrição inválida! Mínimo de 5 letras.")
        self._descricao = valor.strip()

    # Deixa LER o preço
    @property
    def preco(self):
        return self._preco

    # Aceita texto ou número, mas só guarda se for um preço válido
    @preco.setter
    def preco(self, valor):
        if isinstance(valor, str):
            valor = converter_preco(valor)
        if valor <= 0:
            raise ValueError("O preço precisa ser maior que zero!")
        self._preco = round(valor, 2)

    # Texto mostrado no print(produto)
    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f}"

    # Campos que serão gravados no arquivo
    def para_registro(self):
        return [self.codigo, self.nome, self.descricao, str(self.preco)]


# POO: ABSTRAÇÃO -> esconde como os produtos são carregados e salvos no arquivo (listar, buscar, cadastrar, salvar)
# Lista de produtos à venda (o catálogo TEM produtos), salva em arquivo
class CatalogoProdutos:
    # Cria a lista e carrega os produtos já salvos
    def __init__(self, arquivo):
        self.arquivo = arquivo
        self.produtos = []
        for campos in arquivo.ler():
            # Ignora linhas incompletas ou com dados inválidos
            if len(campos) != 4:
                continue
            try:
                self.produtos.append(Produto(campos[1], campos[2], campos[3], campos[0]))
            except ValueError as erro:
                print("Produto ignorado no arquivo:", erro)

    # Diz se não há nenhum produto cadastrado
    def esta_vazio(self):
        return len(self.produtos) == 0

    # Verifica se já existe produto com esse nome (sem diferenciar maiúsculas)
    def existe(self, nome):
        for produto in self.produtos:
            if produto.nome.lower() == nome.strip().lower():
                return True
        return False

    # Devolve o produto pelo número mostrado no menu (começa em 1), ou None se não existir
    def buscar_por_numero(self, numero):
        if numero < 1:
            return None
        try:
            return self.produtos[numero - 1]
        except IndexError:
            return None

    # Mostra os produtos numerados, com preço e descrição
    def listar(self):
        if self.esta_vazio():
            print("Nenhum produto cadastrado!")
            return
        numero = 1
        for produto in self.produtos:
            print(f"{numero} - {produto}")
            print(f"    {produto.descricao}")
            numero = numero + 1

    # Adiciona um produto novo (recusa nome repetido) e salva no arquivo
    def cadastrar(self, produto):
        if self.existe(produto.nome):
            raise ValueError("Produto já cadastrado.")
        self.produtos.append(produto)
        self.salvar()

    # Grava todos os produtos no arquivo
    def salvar(self):
        registros = []
        for produto in self.produtos:
            registros.append(produto.para_registro())
        self.arquivo.gravar(registros)

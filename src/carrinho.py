from produto import Produto


class ItemCarrinho:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def subtotal(self):
        return round(self.produto.preco * self.quantidade, 2)

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome} - R$ {self.subtotal():.2f}"


class Carrinho:
    def __init__(self):
        self.itens = []

    def esta_vazio(self):
        return len(self.itens) == 0

    def adicionar(self, produto, quantidade):
        if not isinstance(produto, Produto):
            raise TypeError("Só é possível adicionar produtos ao carrinho")
        if quantidade <= 0:
            raise ValueError("Quantidade inválida!")
        for item in self.itens:
            if item.produto.codigo == produto.codigo:
                item.quantidade = item.quantidade + quantidade
                return
        self.itens.append(ItemCarrinho(produto, quantidade))

    def total(self):
        soma = 0
        for item in self.itens:
            soma = soma + item.subtotal()
        return round(soma, 2)

    def descricao(self):
        texto = ""
        for item in self.itens:
            if texto != "":
                texto = texto + ", "
            texto = texto + f"{item.quantidade}x {item.produto.nome}"
        return texto

    def copiar_itens(self):
        copia = []
        for item in self.itens:
            copia.append(ItemCarrinho(item.produto, item.quantidade))
        return copia

    def limpar(self):
        self.itens = []

    def exibir(self):
        print("\n--- Carrinho ---")
        for item in self.itens:
            print(item)
        print(f"Total: R$ {self.total():.2f}")

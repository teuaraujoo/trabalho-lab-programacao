from produto import Produto


# POO: ABSTRAÇÃO -> representa um item do carrinho só com o que importa (produto, quantidade, subtotal)
# Um produto dentro do carrinho junto com a quantidade escolhida
class ItemCarrinho:
    # Guarda o produto e a quantidade
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    # Preço do produto vezes a quantidade
    def subtotal(self):
        return round(self.produto.preco * self.quantidade, 2)

    # Texto do item, ex.: "2x Arroz - R$ 49.80"
    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome} - R$ {self.subtotal():.2f}"


# POO: ABSTRAÇÃO + ENCAPSULAMENTO -> a lista de itens só é alterada pelos métodos do carrinho (adicionar, limpar...)
# Carrinho de compras (o carrinho TEM itens)
class Carrinho:
    # A lista nasce no __init__: cada carrinho tem a sua
    def __init__(self):
        self.itens = []

    # Diz se o carrinho não tem itens
    def esta_vazio(self):
        return len(self.itens) == 0

    # Adiciona o produto; se ele já estiver no carrinho, só soma a quantidade
    def adicionar(self, produto, quantidade):
        if not isinstance(produto, Produto):
            raise TypeError("Só é possível adicionar produtos ao carrinho")
        if quantidade <= 0:
            raise ValueError("Quantidade inválida!")
        # Produto já está no carrinho: aumenta a quantidade
        for item in self.itens:
            if item.produto.codigo == produto.codigo:
                item.quantidade = item.quantidade + quantidade
                return
        self.itens.append(ItemCarrinho(produto, quantidade))

    # Soma os subtotais de todos os itens
    def total(self):
        soma = 0
        for item in self.itens:
            soma = soma + item.subtotal()
        return round(soma, 2)

    # Resumo da compra em uma linha, ex.: "2x Arroz, 1x Feijão"
    def descricao(self):
        texto = ""
        for item in self.itens:
            if texto != "":
                texto = texto + ", "
            texto = texto + f"{item.quantidade}x {item.produto.nome}"
        return texto

    # Cópia dos itens, para a nota fiscal continuar correta depois que o carrinho é limpo
    def copiar_itens(self):
        copia = []
        for item in self.itens:
            copia.append(ItemCarrinho(item.produto, item.quantidade))
        return copia

    # Esvazia o carrinho
    def limpar(self):
        self.itens = []

    # Mostra os itens e o total na tela
    def exibir(self):
        print("\n--- Carrinho ---")
        for item in self.itens:
            print(item)
        print(f"Total: R$ {self.total():.2f}")

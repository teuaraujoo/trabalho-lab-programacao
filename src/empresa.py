class Empresa:
    def __init__(self, nome, cnpj, telefone, chave_pix):
        self.nome = nome
        self.cnpj = cnpj
        self.telefone = telefone
        self.chave_pix = chave_pix

    def __str__(self):
        return f"{self.nome} - CNPJ {self.cnpj}"


EMPRESA = Empresa(
    "Dogs Supermercado",
    "74.048.200/0001-50",
    "(79) 9 8818-7373",
    "85c96032-b2ad-4f76-9ad5-21f036489845",
)

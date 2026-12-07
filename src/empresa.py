# POO: ABSTRAÇÃO -> representa a empresa só com os dados necessários para a nota fiscal e o PIX
# Dados fixos da empresa, usados na nota fiscal e no PIX
class Empresa:
    # Guarda nome, CNPJ, telefone e chave PIX da empresa
    def __init__(self, nome, cnpj, telefone, chave_pix):
        self.nome = nome
        self.cnpj = cnpj
        self.telefone = telefone
        self.chave_pix = chave_pix

    # Texto mostrado no print(empresa)
    def __str__(self):
        return f"{self.nome} - CNPJ {self.cnpj}"


# Constante (combinado: NOME_EM_MAIUSCULAS) com os dados do supermercado
EMPRESA = Empresa(
    "Dogs Supermercado",
    "74.048.200/0001-50",
    "(79) 9 8818-7373",
    "85c96032-b2ad-4f76-9ad5-21f036489845",
)

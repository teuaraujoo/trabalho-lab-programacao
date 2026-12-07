import uuid
from datetime import datetime


class NotaFiscal:
    LINHA = "=" * 40
    SEPARADOR = "-" * 40

    def __init__(self, empresa, itens, total, metodo, cliente=None):
        self.numero = str(uuid.uuid4())
        self.data = datetime.now()
        self.empresa = empresa
        self.itens = itens
        self.total = total
        self.metodo = metodo
        self.cliente = cliente

    def imprimir(self):
        print(self.LINHA)
        print("              NOTA FISCAL")
        print(self.LINHA)
        print("EMPRESA")
        print("Nome:", self.empresa.nome)
        print("CNPJ:", self.empresa.cnpj)
        print("Telefone:", self.empresa.telefone)
        print(self.SEPARADOR)

        print("CLIENTE")
        if self.cliente is not None:
            print("Nome:", self.cliente.nome)
            print("CPF:", self.cliente.cpf_formatado())
            print("Telefone:", self.cliente.telefone_formatado())
        else:
            print("Consumidor não identificado")
        print(self.SEPARADOR)

        print("COMPRA")
        print("Número:", self.numero)
        print("Data:", self.data.strftime("%d/%m/%Y %H:%M"))
        print("Pagamento:", self.metodo)
        print()
        for item in self.itens:
            print(item)

        print(self.SEPARADOR)
        print(f"TOTAL: R$ {self.total:.2f}")
        print(self.LINHA)
        print("      OBRIGADO PELA PREFERÊNCIA!")
        print(self.LINHA)

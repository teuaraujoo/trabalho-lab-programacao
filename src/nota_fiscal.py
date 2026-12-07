import uuid
from datetime import datetime


# POO: ABSTRAÇÃO -> basta chamar imprimir(); a formatação da nota fica escondida dentro da classe
# Nota fiscal de uma compra finalizada
class NotaFiscal:
    LINHA = "=" * 40       # atributos da CLASSE: iguais para todas as notas
    SEPARADOR = "-" * 40

    # Guarda os dados da compra e gera número único e data/hora atual
    def __init__(self, empresa, itens, total, metodo, cliente=None):
        self.numero = str(uuid.uuid4())
        self.data = datetime.now()
        self.empresa = empresa
        self.itens = itens
        self.total = total
        self.metodo = metodo
        self.cliente = cliente

    # Mostra a nota completa na tela: empresa, cliente, itens e total
    def imprimir(self):
        # Cabeçalho e dados da empresa
        print(self.LINHA)
        print("              NOTA FISCAL")
        print(self.LINHA)
        print("EMPRESA")
        print("Nome:", self.empresa.nome)
        print("CNPJ:", self.empresa.cnpj)
        print("Telefone:", self.empresa.telefone)
        print(self.SEPARADOR)

        # Dados do cliente, se ele se identificou (senão, consumidor anônimo)
        print("CLIENTE")
        if self.cliente is not None:
            print("Nome:", self.cliente.nome)
            print("CPF:", self.cliente.cpf_formatado())
            print("Telefone:", self.cliente.telefone_formatado())
        else:
            print("Consumidor não identificado")
        print(self.SEPARADOR)

        # Dados da compra e lista de itens
        print("COMPRA")
        print("Número:", self.numero)
        print("Data:", self.data.strftime("%d/%m/%Y %H:%M"))
        print("Pagamento:", self.metodo)
        print()
        for item in self.itens:
            print(item)

        # Total e rodapé
        print(self.SEPARADOR)
        print(f"TOTAL: R$ {self.total:.2f}")
        print(self.LINHA)
        print("      OBRIGADO PELA PREFERÊNCIA!")
        print(self.LINHA)

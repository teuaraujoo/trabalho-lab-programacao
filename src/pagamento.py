from abc import ABC, abstractmethod

from terminal import confirmar, ler_decimal


# POO: ABSTRAÇÃO -> agrupa o resultado de um pagamento (sucesso, mensagem, comprovante) em um só objeto
# Resposta de um pagamento: se deu certo, a mensagem e o comprovante (só no PIX)
class ResultadoPagamento:
    # O comprovante é opcional: se ninguém informar, fica None
    def __init__(self, sucesso, mensagem, comprovante=None):
        self.sucesso = sucesso
        self.mensagem = mensagem
        self.comprovante = comprovante

    # Texto mostrado no print(resultado)
    def __str__(self):
        return self.mensagem


# POO: ABSTRAÇÃO -> classe abstrata (ABC) com o método abstrato processar(); é a base para HERANÇA e POLIMORFISMO
# Classe abstrata (um "contrato"): toda forma de pagamento TEM que implementar processar()
class Pagamento(ABC):
    # Nome digitado pelo usuário e se essa forma exige identificar o cliente
    def __init__(self, nome, exige_cliente=False):
        self.nome = nome
        self.exige_cliente = exige_cliente

    # Executa o pagamento e devolve um ResultadoPagamento (cada filha faz do seu jeito)
    @abstractmethod
    def processar(self, total, carrinho, cliente):
        pass

    # Texto mostrado no print(pagamento)
    def __str__(self):
        return self.nome


# POO: HERANÇA + POLIMORFISMO -> herda de Pagamento e implementa processar() do seu jeito (calcula o troco)
# Pagamento em dinheiro É UM Pagamento: confere o valor recebido e calcula o troco
class PagamentoDinheiro(Pagamento):
    # Aproveita o __init__ da mãe com o nome "dinheiro"
    def __init__(self):
        super().__init__("dinheiro")

    # Pede o valor recebido, recusa se for menor que o total e calcula o troco
    def processar(self, total, carrinho, cliente):
        recebido = ler_decimal(f"Valor recebido (total R$ {total:.2f}): R$ ")
        if round(recebido, 2) < total:
            return ResultadoPagamento(False, "Valor insuficiente.")
        troco = recebido - total
        return ResultadoPagamento(True, f"Pago em dinheiro. Troco: R$ {troco:.2f}")


# POO: HERANÇA + POLIMORFISMO -> herda de Pagamento e implementa processar() do seu jeito (simulação aprovada)
# Pagamento em cartão É UM Pagamento: simulação, sempre aprovado
class PagamentoCartao(Pagamento):
    # Aproveita o __init__ da mãe com o nome "cartao"
    def __init__(self):
        super().__init__("cartao")

    # Aprova direto (não há maquininha de verdade)
    def processar(self, total, carrinho, cliente):
        return ResultadoPagamento(True, "Pagamento aprovado via cartão.")


# POO: HERANÇA + POLIMORFISMO -> herda de Pagamento e implementa processar() do seu jeito (gera QR Codes)
# Pagamento via PIX É UM Pagamento: gera QR Code de cobrança e, após a confirmação, o de comprovante
class PagamentoPix(Pagamento):
    # Aproveita o __init__ da mãe e guarda o que é novo: empresa e gerador de QR Code
    def __init__(self, empresa, gerador_qrcode):
        super().__init__("pix", exige_cliente=True)
        self.empresa = empresa
        self.gerador_qrcode = gerador_qrcode

    # Gera a cobrança, pergunta se foi paga e, se sim, gera o comprovante
    def processar(self, total, carrinho, cliente):
        # Monta os dados da cobrança e gera o QR Code
        dados_cobranca = (
            f"chave_pix_empresa={self.empresa.chave_pix};valor={total:.2f};"
            f"descricao={carrinho.descricao()};status=PENDENTE"
        )
        self.gerador_qrcode.gerar_cobranca(cliente, dados_cobranca)

        # Cliente não confirmou o pagamento: encerra sem comprovante
        if not confirmar("Pagamento realizado?"):
            return ResultadoPagamento(False, "Pagamento PIX não confirmado.")

        # Monta os dados do comprovante e gera o QR Code dele
        dados_comprovante = (
            f"chave_pix_empresa={self.empresa.chave_pix};valor={total:.2f};"
            f"descricao={carrinho.descricao()};status=PAGO;"
            f"chave_pix_cliente={cliente.cpf};cliente={cliente.nome}"
        )
        comprovante = self.gerador_qrcode.gerar_comprovante(cliente, dados_comprovante)
        return ResultadoPagamento(True, "Pagamento aprovado via PIX.", comprovante)

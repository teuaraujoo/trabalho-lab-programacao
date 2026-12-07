from abc import ABC, abstractmethod

from terminal import confirmar, ler_decimal


class ResultadoPagamento:
    def __init__(self, sucesso, mensagem, comprovante=None):
        self.sucesso = sucesso
        self.mensagem = mensagem
        self.comprovante = comprovante

    def __str__(self):
        return self.mensagem


class Pagamento(ABC):
    def __init__(self, nome, exige_cliente=False):
        self.nome = nome
        self.exige_cliente = exige_cliente

    @abstractmethod
    def processar(self, total, carrinho, cliente):
        pass

    def __str__(self):
        return self.nome


class PagamentoDinheiro(Pagamento):
    def __init__(self):
        super().__init__("dinheiro")

    def processar(self, total, carrinho, cliente):
        recebido = ler_decimal(f"Valor recebido (total R$ {total:.2f}): R$ ")
        if round(recebido, 2) < total:
            return ResultadoPagamento(False, "Valor insuficiente.")
        troco = recebido - total
        return ResultadoPagamento(True, f"Pago em dinheiro. Troco: R$ {troco:.2f}")


class PagamentoCartao(Pagamento):
    def __init__(self):
        super().__init__("cartao")

    def processar(self, total, carrinho, cliente):
        return ResultadoPagamento(True, "Pagamento aprovado via cartão.")


class PagamentoPix(Pagamento):
    def __init__(self, empresa, gerador_qrcode):
        super().__init__("pix", exige_cliente=True)
        self.empresa = empresa
        self.gerador_qrcode = gerador_qrcode

    def processar(self, total, carrinho, cliente):
        dados_cobranca = (
            f"chave_pix_empresa={self.empresa.chave_pix};valor={total:.2f};"
            f"descricao={carrinho.descricao()};status=PENDENTE"
        )
        self.gerador_qrcode.gerar_cobranca(cliente, dados_cobranca)

        if not confirmar("Pagamento realizado?"):
            return ResultadoPagamento(False, "Pagamento PIX não confirmado.")

        dados_comprovante = (
            f"chave_pix_empresa={self.empresa.chave_pix};valor={total:.2f};"
            f"descricao={carrinho.descricao()};status=PAGO;"
            f"chave_pix_cliente={cliente.cpf};cliente={cliente.nome}"
        )
        comprovante = self.gerador_qrcode.gerar_comprovante(cliente, dados_comprovante)
        return ResultadoPagamento(True, "Pagamento aprovado via PIX.", comprovante)

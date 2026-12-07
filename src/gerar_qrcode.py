import uuid
from pathlib import Path

import qrcode


# POO: ABSTRAÇÃO + ENCAPSULAMENTO -> expõe gerar_cobranca()/gerar_comprovante() e esconde o método interno _salvar()
# Cria imagens PNG de QR Code nas pastas de cobranças e de comprovantes
class GeradorQRCode:
    # Pasta principal onde as imagens serão salvas
    def __init__(self, pasta_base):
        self.pasta_base = Path(pasta_base)

    # Uso interno: cria a pasta do cliente, gera o QR Code e salva com nome único
    def _salvar(self, subpasta, cliente, dados):
        pasta = self.pasta_base / subpasta / cliente.nome
        pasta.mkdir(parents=True, exist_ok=True)
        arquivo = pasta / f"pagamento_{uuid.uuid1()}.png"
        imagem = qrcode.make(dados)
        imagem.save(arquivo)
        return arquivo

    # Gera o QR Code da cobrança (status PENDENTE)
    def gerar_cobranca(self, cliente, dados):
        arquivo = self._salvar("cobrancas", cliente, dados)
        print(f"QR Code da cobrança gerado em: {arquivo}")
        return arquivo

    # Gera o QR Code do comprovante (status PAGO)
    def gerar_comprovante(self, cliente, dados):
        arquivo = self._salvar("comprovantes", cliente, dados)
        print(f"QR Code do comprovante gerado em: {arquivo}")
        return arquivo

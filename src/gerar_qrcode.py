import uuid
from pathlib import Path

import qrcode


class GeradorQRCode:
    def __init__(self, pasta_base):
        self.pasta_base = Path(pasta_base)

    def _salvar(self, subpasta, cliente, dados):
        pasta = self.pasta_base / subpasta / cliente.nome
        pasta.mkdir(parents=True, exist_ok=True)
        arquivo = pasta / f"pagamento_{uuid.uuid1()}.png"
        imagem = qrcode.make(dados)
        imagem.save(arquivo)
        return arquivo

    def gerar_cobranca(self, cliente, dados):
        arquivo = self._salvar("cobrancas", cliente, dados)
        print(f"QR Code da cobrança gerado em: {arquivo}")
        return arquivo

    def gerar_comprovante(self, cliente, dados):
        arquivo = self._salvar("comprovantes", cliente, dados)
        print(f"QR Code do comprovante gerado em: {arquivo}")
        return arquivo

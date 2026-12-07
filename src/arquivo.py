from pathlib import Path

class ArquivoTexto:
    SEPARADOR = ";" 

    def __init__(self, caminho):
        self.caminho = caminho

    def ler(self):
        registros = []
        arquivo = None
        try:
            arquivo = open(self.caminho, "r", encoding="utf-8")
            for linha in arquivo.read().split("\n"):
                if linha != "":
                    registros.append(linha.split(self.SEPARADOR))
        except FileNotFoundError:
            print(f"Arquivo {self.caminho} ainda não existe. Começando sem dados.")
        finally:
            if arquivo:
                arquivo.close()
        return registros

    def gravar(self, registros):
        Path(self.caminho).parent.mkdir(parents=True, exist_ok=True)
        arquivo = None
        try:
            arquivo = open(self.caminho, "w", encoding="utf-8")
            for campos in registros:
                arquivo.write(self.SEPARADOR.join(campos) + "\n")
        finally:
            if arquivo:
                arquivo.close()

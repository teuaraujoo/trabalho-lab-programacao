from pathlib import Path


# POO: ABSTRAÇÃO -> quem usa só chama ler() e gravar(), sem se preocupar em abrir/fechar o arquivo
# Lê e grava registros em um arquivo de texto (um registro por linha, campos separados por ";")
class ArquivoTexto:
    SEPARADOR = ";"  # atributo da CLASSE: igual para todos os arquivos

    # Guarda o caminho do arquivo
    def __init__(self, caminho):
        self.caminho = caminho

    # Lê o arquivo e devolve uma lista de registros (cada registro é uma lista de campos)
    def ler(self):
        registros = []
        arquivo = None
        try:
            arquivo = open(self.caminho, "r", encoding="utf-8")
            # Cada linha não vazia vira uma lista de campos
            for linha in arquivo.read().split("\n"):
                if linha != "":
                    registros.append(linha.split(self.SEPARADOR))
        except FileNotFoundError:
            print(f"Arquivo {self.caminho} ainda não existe. Começando sem dados.")
        finally:
            # SEMPRE executa: fecha o arquivo se ele foi aberto
            if arquivo:
                arquivo.close()
        return registros

    # Grava todos os registros no arquivo, substituindo o conteúdo anterior
    def gravar(self, registros):
        Path(self.caminho).parent.mkdir(parents=True, exist_ok=True)
        arquivo = None
        try:
            arquivo = open(self.caminho, "w", encoding="utf-8")
            # Junta os campos de cada registro com ";" e escreve uma linha
            for campos in registros:
                arquivo.write(self.SEPARADOR.join(campos) + "\n")
        finally:
            # SEMPRE executa: fecha o arquivo se ele foi aberto
            if arquivo:
                arquivo.close()

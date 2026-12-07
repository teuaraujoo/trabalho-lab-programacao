
import sys
from pathlib import Path

PASTA_SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(PASTA_SRC))

from supermercado import Supermercado

RAIZ_PROJETO = PASTA_SRC.parent
PASTA_DADOS = RAIZ_PROJETO / "dados"
PASTA_QRCODES = RAIZ_PROJETO / "arquivos" / "qrcodes"

if __name__ == "__main__":
    sistema = Supermercado(PASTA_DADOS, PASTA_QRCODES)
    sistema.executar()

# TODO (caso dê tempo):
#   - testes automatizados
#   - validação de CNPJ + cadastro de cliente CNPJ
#   - cupons de desconto e/ou produtos em promoção
#   - vencimento de produto -> impedir venda + dar desconto
#   - exclusão e edição de clientes e produtos (CRUD completo)
#   - pagamento internacional (conversão de moedas)
#   - código de barras -> identificar o produto pelo código digitado
#   - simulação de pesagem de produto

import sys
from pathlib import Path

# Permite rodar com "python src/main.py" de qualquer pasta (os módulos de src/ se encontram)
PASTA_SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(PASTA_SRC))

from supermercado import Supermercado

# Pastas fixas na raiz do projeto, onde ficam os dados salvos e os QR Codes gerados
RAIZ_PROJETO = PASTA_SRC.parent
PASTA_DADOS = RAIZ_PROJETO / "dados"
PASTA_QRCODES = RAIZ_PROJETO / "arquivos" / "qrcodes"

# Ponto de partida do programa: cria o sistema e mostra o menu
if __name__ == "__main__":
    sistema = Supermercado(PASTA_DADOS, PASTA_QRCODES)
    sistema.executar()

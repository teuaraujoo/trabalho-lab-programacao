# Mantém só os números de um texto, de forma recursiva (ex.: "(79) 9 8818" -> "7998818")
def manter_digitos(texto):
    # CASO BASE: texto vazio não tem dígitos
    if texto == "":
        return ""
    # CASO RECURSIVO: olha a primeira letra e repete com o resto do texto
    if texto[0].isdigit():
        return texto[0] + manter_digitos(texto[1:])
    return manter_digitos(texto[1:])


# Soma cada dígito multiplicado pelo seu peso (o peso diminui 1 a cada dígito), de forma recursiva
def somar_pesos(digitos, peso):
    # CASO BASE: sem dígitos, a soma é 0
    if digitos == "":
        return 0
    # CASO RECURSIVO: primeiro dígito x peso + soma do resto com peso - 1
    return int(digitos[0]) * peso + somar_pesos(digitos[1:], peso - 1)


# Calcula um dígito verificador do CPF a partir dos dígitos anteriores
def calcular_digito_verificador(base):
    resto = somar_pesos(base, len(base) + 1) % 11
    if resto < 2:
        return 0
    return 11 - resto


# Remove pontos, traço e espaços do CPF
def limpar_cpf(cpf):
    return cpf.replace(".", "").replace("-", "").strip()


# Verifica tamanho, dígitos repetidos e os dois dígitos verificadores do CPF
def validar_cpf(cpf):
    cpf = limpar_cpf(cpf)
    # Precisa ter exatamente 11 números
    if not cpf.isdigit() or len(cpf) != 11:
        return False
    # Sequências como 111.111.111-11 são inválidas
    if cpf == cpf[0] * 11:
        return False
    # Confere o 1º dígito verificador (usa os 9 primeiros números)
    if int(cpf[9]) != calcular_digito_verificador(cpf[:9]):
        return False
    # Confere o 2º dígito verificador (usa os 10 primeiros números)
    if int(cpf[10]) != calcular_digito_verificador(cpf[:10]):
        return False
    return True


# Verifica se é um celular: 11 números, DDD sem 0 na frente e 9 logo depois do DDD
def validar_telefone(telefone):
    telefone = manter_digitos(telefone)
    if len(telefone) != 11:
        return False
    if telefone[0] == "0":
        return False
    if telefone[2] != "9":
        return False
    return True


# Tira espaços extras e deixa as iniciais maiúsculas
def limpar_nome(nome):
    return " ".join(nome.split()).title()


# POO: ENCAPSULAMENTO -> atributos protegidos (_nome, _telefone, _cpf) acessados por @property e setters que validam os dados
# Representa um cliente; os setters garantem que os dados sempre são válidos
class Cliente:
    # Cada atribuição abaixo passa pelo setter correspondente
    def __init__(self, nome, telefone, cpf):
        self.nome = nome
        self.telefone = telefone
        self.cpf = cpf

    # Deixa LER o nome
    @property
    def nome(self):
        return self._nome

    # Valida o nome antes de guardar
    @nome.setter
    def nome(self, valor):
        valor = limpar_nome(valor)
        if valor == "" or ";" in valor:
            raise ValueError("Nome inválido!")
        self._nome = valor

    # Deixa LER o telefone
    @property
    def telefone(self):
        return self._telefone

    # Valida o telefone antes de guardar (só os números)
    @telefone.setter
    def telefone(self, valor):
        if not validar_telefone(valor):
            raise ValueError("Telefone inválido! Use DDD + celular, ex.: (79) 9 8818-7373")
        self._telefone = manter_digitos(valor)

    # Deixa LER o CPF
    @property
    def cpf(self):
        return self._cpf

    # Valida o CPF antes de guardar (só os números)
    @cpf.setter
    def cpf(self, valor):
        if not validar_cpf(valor):
            raise ValueError("CPF inválido!")
        self._cpf = limpar_cpf(valor)

    # CPF com máscara 000.000.000-00
    def cpf_formatado(self):
        c = self._cpf
        return f"{c[:3]}.{c[3:6]}.{c[6:9]}-{c[9:]}"

    # Telefone com máscara (00) 0 0000-0000
    def telefone_formatado(self):
        t = self._telefone
        return f"({t[:2]}) {t[2]} {t[3:7]}-{t[7:]}"

    # Ensina o == : dois clientes são iguais se tiverem o mesmo CPF
    def __eq__(self, outro):
        return self.cpf == outro.cpf

    # Texto mostrado no print(cliente)
    def __str__(self):
        return f"{self.nome} (CPF {self.cpf_formatado()})"

    # Campos que serão gravados no arquivo
    def para_registro(self):
        return [self.nome, self.telefone, self.cpf]


# POO: ABSTRAÇÃO -> esconde como os clientes são carregados e salvos no arquivo (buscar_por_cpf, cadastrar, salvar)
# Lista de clientes cadastrados (o cadastro TEM clientes), salva em arquivo
class CadastroClientes:
    # Cria a lista e carrega os clientes já salvos
    def __init__(self, arquivo):
        self.arquivo = arquivo
        self.clientes = []
        for campos in arquivo.ler():
            # Ignora linhas incompletas ou com dados inválidos
            if len(campos) != 3:
                continue
            try:
                self.clientes.append(Cliente(campos[0], campos[1], campos[2]))
            except ValueError as erro:
                print("Cliente ignorado no arquivo:", erro)

    # Procura um cliente pelo CPF (devolve None se não achar)
    def buscar_por_cpf(self, cpf):
        cpf = limpar_cpf(cpf)
        for cliente in self.clientes:
            if cliente.cpf == cpf:
                return cliente
        return None

    # Adiciona um cliente novo (recusa CPF repetido) e salva no arquivo
    def cadastrar(self, cliente):
        for existente in self.clientes:
            if existente == cliente:
                raise ValueError("Cliente já cadastrado.")
        self.clientes.append(cliente)
        self.salvar()

    # Grava todos os clientes no arquivo
    def salvar(self):
        registros = []
        for cliente in self.clientes:
            registros.append(cliente.para_registro())
        self.arquivo.gravar(registros)

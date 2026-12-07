def manter_digitos(texto):
    if texto == "":
        return ""
    if texto[0].isdigit():
        return texto[0] + manter_digitos(texto[1:])
    return manter_digitos(texto[1:])


def somar_pesos(digitos, peso):
    if digitos == "":
        return 0
    return int(digitos[0]) * peso + somar_pesos(digitos[1:], peso - 1)


def calcular_digito_verificador(base):
    resto = somar_pesos(base, len(base) + 1) % 11
    if resto < 2:
        return 0
    return 11 - resto


def limpar_cpf(cpf):
    return cpf.replace(".", "").replace("-", "").strip()


def validar_cpf(cpf):
    cpf = limpar_cpf(cpf)
    if not cpf.isdigit() or len(cpf) != 11:
        return False
    if cpf == cpf[0] * 11:
        return False
    if int(cpf[9]) != calcular_digito_verificador(cpf[:9]):
        return False
    if int(cpf[10]) != calcular_digito_verificador(cpf[:10]):
        return False
    return True


def validar_telefone(telefone):
    telefone = manter_digitos(telefone)
    if len(telefone) != 11:
        return False
    if telefone[0] == "0":
        return False
    if telefone[2] != "9":
        return False
    return True


def limpar_nome(nome):
    return " ".join(nome.split()).title()


class Cliente:
    def __init__(self, nome, telefone, cpf):
        self.nome = nome
        self.telefone = telefone
        self.cpf = cpf

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        valor = limpar_nome(valor)
        if valor == "" or ";" in valor:
            raise ValueError("Nome inválido!")
        self._nome = valor

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, valor):
        if not validar_telefone(valor):
            raise ValueError("Telefone inválido! Use DDD + celular, ex.: (79) 9 8818-7373")
        self._telefone = manter_digitos(valor)

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, valor):
        if not validar_cpf(valor):
            raise ValueError("CPF inválido!")
        self._cpf = limpar_cpf(valor)

    def cpf_formatado(self):
        c = self._cpf
        return f"{c[:3]}.{c[3:6]}.{c[6:9]}-{c[9:]}"

    def telefone_formatado(self):
        t = self._telefone
        return f"({t[:2]}) {t[2]} {t[3:7]}-{t[7:]}"

    def __eq__(self, outro):
        return self.cpf == outro.cpf

    def __str__(self):
        return f"{self.nome} (CPF {self.cpf_formatado()})"

    def para_registro(self):
        return [self.nome, self.telefone, self.cpf]


class CadastroClientes:
    def __init__(self, arquivo):
        self.arquivo = arquivo
        self.clientes = []
        for campos in arquivo.ler():
            if len(campos) != 3:
                continue
            try:
                self.clientes.append(Cliente(campos[0], campos[1], campos[2]))
            except ValueError as erro:
                print("Cliente ignorado no arquivo:", erro)

    def buscar_por_cpf(self, cpf):
        cpf = limpar_cpf(cpf)
        for cliente in self.clientes:
            if cliente.cpf == cpf:
                return cliente
        return None

    def cadastrar(self, cliente):
        for existente in self.clientes:
            if existente == cliente:
                raise ValueError("Cliente já cadastrado.")
        self.clientes.append(cliente)
        self.salvar()

    def salvar(self):
        registros = []
        for cliente in self.clientes:
            registros.append(cliente.para_registro())
        self.arquivo.gravar(registros)

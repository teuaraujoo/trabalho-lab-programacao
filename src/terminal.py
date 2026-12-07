# Lê um número inteiro, repetindo até o usuário digitar um valor válido e maior ou igual ao mínimo
def ler_inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros!")
        else:
            # Só executa se não houve erro na conversão
            if valor >= minimo:
                return valor
            print(f"Digite um número maior ou igual a {minimo}.")


# Lê um número decimal (aceita vírgula ou ponto), repetindo até ser válido e maior ou igual ao mínimo
def ler_decimal(mensagem, minimo=0):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Digite apenas números! Ex.: 4.99 ou 4,99")
        else:
            # Só executa se não houve erro na conversão
            if valor >= minimo:
                return valor
            print(f"Digite um número maior ou igual a {minimo}.")


# Faz uma pergunta de sim/não e devolve True se a resposta for "s"
def confirmar(mensagem):
    resposta = input(f"{mensagem} (s/n): ")
    return resposta.strip().lower() == "s"

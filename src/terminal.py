def ler_inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros!")
        else:
            if valor >= minimo:
                return valor
            print(f"Digite um número maior ou igual a {minimo}.")

def ler_decimal(mensagem, minimo=0):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Digite apenas números! Ex.: 4.99 ou 4,99")
        else:
            if valor >= minimo:
                return valor
            print(f"Digite um número maior ou igual a {minimo}.")

def confirmar(mensagem):
    resposta = input(f"{mensagem} (s/n): ")
    return resposta.strip().lower() == "s"

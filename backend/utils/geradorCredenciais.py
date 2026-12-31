import random


def gerarCredenciais(nome_completo: str):
    numeros_login = random.randint(1000, 9999)
    login = f"{nome_completo}{numeros_login}"
    senha = random.randint(1000, 9999)
    return login, senha


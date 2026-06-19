def carregar_mundo(nome_arquivo):
    mundo = []

    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            mundo.append(linha.strip().split())

    return mundo

def mostrar_mundo(mundo):
    for linha in mundo:
        print(" ".join(linha))

def salvar_mundo(nome_arquivo: str, mundo: list[list[str]]) -> None:
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for linha in mundo:
            arquivo.write(" ".join(linha) + "\n")
import fileHandler as fh
from random import choice

def jogar():
    lista_palavras = list()
    arquivo = fh.abrirArquivoLeitura('palavras.txt')
    for linha in arquivo:
        palavras = linha.strip()
        lista_palavras.append(palavra)

palavra_sorteada = choice(lista_palavras)

for x in range(50):
    print()
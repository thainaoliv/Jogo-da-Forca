import jogo as j
import fileHandler as fh

#Funçao Menu *Criar um menu realmente*
def mostrar_menu():
    print('='*30)
    print(' ' * 7 + 'JOGO DA FORCA')
    print('='*30)
    print('\n1 - JOGAR')
    print('\n1 - SCORE')
    print('\n1 - SAIR\n')
    print('='*30)

arquivo = 'score.txt'
if fh.existeArquivo(arquivo):
    print('Arquivo foi localizado no computador.')
else:
    print('Arquivo não existe.')
    fh.criarArquivo(arquivo)

while True:
    mostrar_menu()
    opcao = int(input('Escolha a opção (1/2/3): '))

    match (opcao):
        case 1:
            print('Iniciar Jogo!')
            
        case 2:
            print('SCORE')
        case 3:
            print('Saindo do  Jogo... Até mais!')
            break
        case _:
            print('Opção Inválida. Tente Outra opção')
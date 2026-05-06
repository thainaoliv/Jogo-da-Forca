#Verificando se o arquivo existe
def existeArquivo(nomeArquivo):
    try:
        a = open(nomeArquivo, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

# Testar o arquivo aberto
def abrirArquivoLeitura(nomeArquivo):
    try:
        a = open(nomeArquivo, 'r')
    except:
        print('Não foi possivel abrir para leitura')
    else:
        print(f'Arquivo {nomeArquivo} aberto com sucesso!\n')
        return a

#Criar arquivo
def criarArquivo(nomeArquivo):
    try:
        a = open(nomeArquivo, 'wt+')
        a.close()
    except:
        print('Erro na criação do arquivo.')
    else:
        print(f'Arquivo {nomeArquivo} criando com sucesso!')

#Listar arquivos que existem
def listarArquivos(nomeArquivo):
    try:
        a = open(nomeArquivo, 'rt')
    except:
        print('Erro ao ler o arquivo.')
    else: #se deu certo    
        dados = a.readline()
    finally: #listando ou não
        a.close()

#inserinndo score
def inserir_score(nomeArquivo, nomeJogador, score):
    try:
        a = open(nomeArquivo, 'at')
    except:
        print('Erro ao abrir Arquivo.')
    else:
        a.write(f'{nomeJogador}; {score}')
    finally:
        a.close()
    
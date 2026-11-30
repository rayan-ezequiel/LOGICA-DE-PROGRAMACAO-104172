from dataclasses import dataclass
import os
os.system('cls' if os.name == 'nt' else 'clear')

# ONDE OS DADOS SERÃO SALVOS.
ARQUIVO = "gestao_clientes.csv"

# CLASSE PARA DEFINIR TODOS OS DADOS DE UM CLIENTE. 
@dataclass
class Cliente:
    nome: str
    idade: str
    telefone: str
    
def salvar_clientes():
    print('\n== CADASTRAR CLIENTE ==')
    novo_cliente = Cliente(
        nome=input('Digite seu nome: '),
        email=input('Digite seu email: '),
        telefone=input('Digite seu telefone: ')
    )
    with open(ARQUIVO, 'a') as arquivo_clientes:
# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES NO ARQUIVO GESTÃO_CLIENTES.CSV.
def mostrar_todos_clientes():
    print('\n== MOSTRAR TODOS OS CLIENTE ==')
    
while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTE
2 - EXIBIR TODOS OS CLIENTES
3 - SAIR
''')
    opcao = int(input('\nESCOLHA:'))
    match opcao:
        case 1:
            salvar_clientes()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print('\nOpção inválida tente novamente.')
    input('Pressione uma tecla para continuar...')
    os.system('cls' if os.name == 'nt' else 'clear')
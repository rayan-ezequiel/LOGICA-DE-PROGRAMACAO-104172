from dataclasses import dataclass
import os

os.system('cls' if os.name == 'nt' else 'clear')

# ONDE OS DADOS SERÃO SALVOS.
ARQUIVO = "gestao_clientes.csv"

# CLASSE PARA DEFINIR TODOS OS DADOS DE UM CLIENTE.
@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

def salvar_clientes():
    print('\n== CADASTRAR CLIENTE ==')
    novo_cliente = Cliente(
        nome=input('Digite seu nome: '),
        email=input('Digite seu email: '),
        telefone=input('Digite seu telefone: ')
    )
    with open(ARQUIVO, 'a') as arquivo_clientes:
        arquivo_clientes.write(f'{novo_cliente.nome},{novo_cliente.email},{novo_cliente.telefone}\n')
    print('Cliente cadastrado com sucesso!')

# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES NO ARQUIVO GESTÃO_CLIENTES.CSV.
def mostrar_todos_clientes():
    print('\n== MOSTRAR TODOS OS CLIENTES ==')
    lista_clientes = []
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, email, telefone = linha.strip().split(',')
            lista_clientes.append(Cliente(nome, email, telefone))
    for c in lista_clientes:
        print(f'Nome: {c.nome}')
        print(f'E-mail: {c.email}')
        print(f'Telefone: {c.telefone}')

# FUNÇÃO PARA EXCLUIR UM CLIENTE PELO NOME.
def excluir_cliente():
    print('\n== EXCLUIR CLIENTE ==')
    nome_excluir = input('Digite o nome do cliente que deseja excluir: ')
    lista_clientes = []
    
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, email, telefone = linha.strip().split(',')
            if nome != nome_excluir:
                lista_clientes.append(Cliente(nome, email, telefone))
                
    with open(ARQUIVO, 'w') as arquivo_clientes:
        for c in lista_clientes:
            arquivo_clientes.write(f'{c.nome},{c.email},{c.telefone}\n')
            
    print('Operação concluída!')

while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTE
2 - EXIBIR TODOS OS CLIENTES
3 - EXCLUIR CLIENTE
4 - SAIR
''')
    opcao = int(input('\nESCOLHA:'))
    match opcao:
        case 1:
            salvar_clientes()
        case 2:
            mostrar_todos_clientes()
        case 3:
            excluir_cliente()
        case 4:
            exit()
        case _:
            print('\nOpção inválida tente novamente.')
    input('Pressione uma tecla para continuar...')
    os.system('cls' if os.name == 'nt' else 'clear')

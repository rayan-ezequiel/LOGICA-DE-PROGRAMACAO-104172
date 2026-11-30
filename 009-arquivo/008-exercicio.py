import os
from dataclasses import dataclass

os.system('cls || clear')

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

ARQUIVO = 'dados_clientes.csv'
QUANTIDADE_CLIENTES = 2
lista_clientes = []

def salvar_cliente(lista_clientes):
    # Salvando em um arquivo.
    with open(ARQUIVO, 'a') as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n')
    print('Cliente salvo com sucesso! \n')

def ler_dados_clientes():
    # Lendo dados de um arquivo.
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            print(linha.strip())

novo_cliente = Clientes(
    nome= input('Digite seu nome: '),
    idade= int(input('Digite sua idade: ')),
    altura=float(input('Digite sua altura: '))
)
lista_clientes.append(novo_cliente)
salvar_cliente(lista_clientes)
ler_dados_clientes()
from rich import print
from rich.panel import Panel
from classes import Colaborador


def lin():
    print('-'*30)
    
def menu(*texto):
    
    ## EXIBIR OPÇÔES
    contador = 1
    msg = ''
    for i in texto:
        msg += f'{contador} - {i} \n'        
        contador += 1 
    print(Panel(msg,width=35,height=8, title= '[blue]SISTEMA DE CADASTRO[/]'))
    
  
def selecionar_opção(msg):
    while True:
        try:
            return int(input(msg))
        except (ValueError,TypeError):
            print('[red]DIGITE A OPÇÃO EM FORMA DE NUMERO[/]')
    
def cadastrar_colaborador():
        nome = str(input(f'Digite o nome do colaborador: '))
        idade = int(input(f'Digite a idade de {nome}: '))
        cargo = str(input(f'Digite o cargo de {nome}: '))
        salario = float(input(f'Digite o salario de {nome}: '))
        dataadm = str(input('Digite a data de admissão: '))
        
        with open('dados.log','at') as arq:
            colaborador = Colaborador(nome,idade,cargo,salario,dataadm)
            arq.write(str(colaborador))
        print(f'O colaborador {nome} foi salvo com sucesso!')
        
def mostrar_colaborador():
    with open('dados.log','r') as arq:
        conteudo = arq.readlines()
        for pessoa in conteudo:
            itens = pessoa.strip().split(';')
            
            print(f'Nome: {itens[0]} | Idade: {itens[1]} | cargo: {itens[2]} | Salario: {itens[3]} | Data Admissão {itens[4]}')


def buscar_colaborador():
    opc = str(input('Digite o nome do colaborador: '))
    with open('dados.log','r') as arq:
        conteudo = arq.readlines()
        encontrado = False
        for pessoa in conteudo:
            itens = pessoa.strip().split(';')
            if opc in itens[0]:
                print(f'Nome: {itens[0]} | Idade: {itens[1]} | cargo: {itens[2]} | Salario: R${itens[3]} | Data Admissão {itens[4]}')
                encontrado = True
        if encontrado == False:
            print('[red]Colaborador não encontrado no sistema[/]')
                

def buscar_cargo():
    opc = str(input('Digite o cargo do colaborador: '))
    with open('dados.log','r') as arq:
        conteudo = arq.readlines()
        encontrado = False
        for pessoa in conteudo:
            itens = pessoa.strip().split(';')
            if opc in itens[2]:
                print(f'Nome: {itens[0]} | Idade: {itens[1]} | cargo: {itens[2]} | Salario: R${itens[3]} | Data Admissão {itens[4]}')
                encontrado = True
        if encontrado == False:
            print(f'[red]Não existe nenhum profissional {opc} no sistema[/]')            
    


def apagar_lista():
    with open('dados.log','w') as arq:
        print('LISTA DELETADA!')       
  
    
    

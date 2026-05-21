from rich import print
from classes import Colaborador
from utils import menu,selecionar_opção,cadastrar_colaborador,mostrar_colaborador,buscar_colaborador,buscar_cargo,apagar_lista


while True:
    menu('CADASTRAR COLABORADOR', 'LISTA DE COLABORADORES','BUSCAR POR NOME','BUSCAR POR CARGO','APAGAR LISTA','SAIR DO PROGRAMA')
    opc = selecionar_opção('Digite a opção desejada: ')
    if opc == 1:
        cadastrar_colaborador()
    elif opc == 2:
        mostrar_colaborador()
    elif opc == 3:
        buscar_colaborador()
    elif opc == 4:
        buscar_cargo()
    elif opc == 5:
        while True:
            opc2 = selecionar_opção('DESEJA APAGAR: \n 1 -SIM:  \n 2- NÃO: ')
            if opc2 == 1:
                apagar_lista()
                break
            else:
                break
    elif opc == 6:
        print(f'[red]FIM DO SISTEMA[/]')
        break
    elif opc > 6:
        print(f'[red]OPÇÂO INVALIDA[/]')
        


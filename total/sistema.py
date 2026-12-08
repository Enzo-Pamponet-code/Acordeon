import os
from rich import print
from rich.panel import Panel
from classes.diario import Diario
from classes.gatilhos import Gatilhos
from classes.ofensiva import Ofensiva
from classes.vicios import Vicios
from classes.xp import Xp
from funcoes import create, public_interface, limitador


def system():
    create()
    try:
        while True:
            print(f'{Ofensiva().dias_exe()["ofensiva_atual"]} dias de ofensiva :fire:')
            public_interface()
            pergunta = limitador('Escolha um entre as opções: ', maximo=5)
            os.system('cls' if os.name == 'nt' else 'clear')
            if pergunta == 1:
                painel = Panel('''1. Salvar
2. Buscar''')
                print(painel)
                pergunta = limitador('Escolha um entre as opções: ', maximo=2)
                if pergunta == 1:
                    Gatilhos().salvar()
                else:
                    Gatilhos().busca()
            elif pergunta == 2:
                painel = Panel('''1. inicio
2. Quebra de ofensiva
3. Dias de ofensiva''')
                print(painel)
                pergunta = limitador('Escolha um entre as opções: ')
                if pergunta == 1:
                    Ofensiva().inicio()
                elif pergunta == 2:
                    Ofensiva().quebra()
                else:
                    Ofensiva().dias()
            elif pergunta == 3:
                painel = Panel('''1. Escrever
2. Ler''')
                print(painel)
                pergunta = limitador('Escolha um entre as opções: ', maximo=2)
                if pergunta == 1:
                    Diario().escrever()
                else:
                    Diario().ler()
            elif pergunta == 4:
                Xp().interface()
                input('Aperte ENTER: ')
            elif pergunta == 5:
                Vicios().insert()
            os.system('cls' if os.name == 'nt' else 'clear')
    except KeyboardInterrupt:
        print('\n[blue]Adeus![/]')
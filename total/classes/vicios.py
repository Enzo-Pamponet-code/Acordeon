from time import sleep

from rich.table import Table

from total.funcoes import *
from datetime import *




class Vicios:
    @staticmethod
    def interface():
        dados = banco_('''SELECT * FROM vicios''').fetchall()
        tabela = Table('Vícios')
        tabela.add_column('DATA')
        for p,c in enumerate(dados):
            tabela.add_row(f'[purple]{p+1}.{c[0]}[/]', f'[blue]{c[1]}[/]')
        print(tabela)
    @staticmethod
    def insert():
        a = datetime.today().date()
        b = a.strftime('%d/%m/%Y')
        Vicios().interface()
        add = input('Qual é o nome do vício que você ira adicionar?: ').strip().lower()
        a = banco_('''SELECT * FROM vicios WHERE nome LIKE ?''', (f'{add}',)).fetchall()
        if len(a) == 0:
            banco_('''INSERT INTO vicios
            (nome, criados)
            VALUES
            (?,?)''', (f'{add}', f'{b}'))
            print('[blue]Implementado com sucesso![/]')
            sleep(3)
        else:
            print('[red bold]Algo inesperado aconteceu[/]')
            sleep(3)
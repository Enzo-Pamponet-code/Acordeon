from rich.table import Table
from total.funcoes import *




class Xp:
    def __init__(self):
        self.xp = experiencia()
        banco_('''UPDATE Xp SET experiencia = ? WHERE nome = ?''', (f'{self.xp}', 'xps'))
    def interface(self):
        dicionario = {'inicio': ' 1', 'quebra de ofensiva': '-1'}
        painel = Panel(title='[green]XP[/]', renderable=f'[blue]Total de [green]xp[/]=[/][purple]{self.xp}[/]')
        print(painel)
        tabela = Table(title='Pontos')
        tabela.add_column('coisas feitas')
        tabela.add_column('xp')
        for c in banco_('SELECT * FROM ofensiva').fetchall():
            c0 = c[0]
            c1 = dicionario[c0]
            tabela.add_row(c0,c1 )
        tabela.add_row('Dias de ofensiva', f' {experiencia()-1}')
        print(tabela)
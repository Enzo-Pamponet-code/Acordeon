from rich.table import Table

from classes.vicios import Vicios
from total.funcoes import *




class Xp:
    @staticmethod
    def interface():
        try:
            Vicios().interface()
            inp  = input('Qual é o vício que você deseja ver o tempo de ofensiva?: ')
            dicionario = {'inicio': ' 1', 'quebra de ofensiva': '-1'}
            painel = Panel(title='[green]XP[/]', renderable=f'[blue]Total de [green]xp[/]=[/][purple]{experiencia(inp)}[/]')
            print(painel)
            tabela = Table(title='Pontos')
            tabela.add_column('coisas feitas')
            tabela.add_column('xp')
            for c in banco_(f'SELECT * FROM ofensiva WHERE nome LIKE "inicio [{inp}]" OR nome LIKE "quebra de ofensiva [{inp}]"').fetchall():
                c0 = c[0]
                if 'inicio' in c0:
                    c01 = 'inicio'
                else:
                    c01 = 'quebra de ofensiva'
                c1 = dicionario[c01]
                tabela.add_row(c0,c1 )
            tabela.add_row('Dias de ofensiva', f' {experiencia(inp)-1}')
            print(tabela)
        except IndexError:
            print('[red bold]O valor que você digitou não está no banco de dados[/]')
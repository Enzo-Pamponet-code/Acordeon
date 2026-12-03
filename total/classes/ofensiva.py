from total.funcoes import *

class Ofensiva:
    @staticmethod
    def quebra():
        data = datetime.today().date()
        fstring = f'{data:%d/%m/%Y}'
        banco_('''INSERT INTO ofensiva
        (nome, data)
        VALUES
        (?,?)''', ('quebra de ofensiva', fstring))
    @staticmethod
    def inicio():
        data = datetime.today().date()
        fstring = f'{data:%d/%m/%Y}'
        if len(buscar('inicio', 'nome', 'ofensiva').fetchall()) == 0:
            banco_('''INSERT INTO ofensiva
            (nome, data)
            VALUES
            (?,?)''', ('inicio', fstring))
        else:
            print('[red bold]Não pode escrever um novo inicio![/]')
            sleep(4)
    @staticmethod
    def dias():
        dataf = buscar('inicio', 'nome', 'ofensiva').fetchall()[0][1]
        split = dataf.split('/')
        data = datetime.fromisoformat(f'{split[2]}-{split[1]}-{split[0]}')
        delta = datetime.today().date() - data.date()
        print(f'[blue]Temos {str(delta).split()[0]} dias da sua longa caminhada para fugir do vício.[/]')
        try:
            dataf = buscar('quebra de ofensiva', 'nome', 'ofensiva').fetchall()[-1][1]
            split = dataf.split('/')
            data = datetime.fromisoformat(f'{split[2]}-{split[1]}-{split[0]}')
            delta = datetime.today().date() - data.date()
            print(f'[purple]Você tem {str(delta).split()[0]} dias desde da sua ultima quebra de ofensiva.[/]')
        except IndexError:
            dataf = str(delta).split()[0]
            print(f'[purple]Você tem {dataf} dias desde da sua ultima quebra de ofensiva.[/]')
        input('Aperte ENTER: ')
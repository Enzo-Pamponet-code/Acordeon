from datetime import timedelta
from classes.vicios import Vicios
from total.funcoes import *
from time import sleep

class Ofensiva:
    @staticmethod
    def quebra():
        Vicios().interface()
        data = datetime.today().date()
        fstring = f'{data:%d/%m/%Y}'
        vicio = input('Digite qual vício você fez?: ').strip().lower()
        busca = buscar(vicio, 'nome', 'vicios').fetchall()
        inicio = banco_('''SELECT * FROM ofensiva WHERE nome LIKE ?''', (f'inicio [{vicio}]',)).fetchall()
        if len(inicio) !=0:
            if len(busca) > 0:
                banco_('''INSERT INTO ofensiva
                (nome, data)
                VALUES
                (?,?)''', (f'quebra de ofensiva [{vicio}]', fstring))
                print('[blue]Dado implementado com sucesso[/]')
                sleep(3)
            else:
                print('[red]Algo invalido[/]')
                sleep(3)
        else:
            print('[red bold]Crie inicio para que possa dizer que a ofensiva foi quebrada[/]')
            sleep(3)
    @staticmethod
    def inicio():
        Vicios().interface()
        data = datetime.today().date()
        fstring = f'{data:%d/%m/%Y}'
        vicio = input('Digite qual vício você quer parar de fazer?: ').strip().lower()
        busca = buscar(vicio, 'nome', 'vicios').fetchall()
        if len(busca) == 1:
            if len(buscar(f'inicio [{vicio}]', 'nome', 'ofensiva').fetchall()) == 0:
                banco_('''INSERT INTO ofensiva
                (nome, data)
                VALUES
                (?,?)''', (f'inicio [{vicio}]', fstring))
                print('[blue bold italic]Dado inserido com sucesso![/]')
                sleep(3)
            else:
                print('[red bold]Não pode escrever um novo inicio![/]')
                sleep(4)
        else:
            print('[red bold]Dado não encontrado no banco de dados[/]')
            sleep(3)
    @staticmethod
    def dias():
        Vicios().interface()
        try:
            dia = input('Qual é o nome do vício que você deseja ver a ofensiva?: ').lower().strip()
            dataf = buscar(f'inicio [{dia}]', 'nome', 'ofensiva').fetchall()[0][1]
            split = dataf.split('/')
            data = datetime.fromisoformat(f'{split[2]}-{split[1]}-{split[0]}')
            delta = datetime.today().date() - data.date()
            delta = delta.days
            if str(delta) == '0:00:00':
                delta = 0
            print(f'[blue]Temos {str(delta).split()[0]} dias da sua longa caminhada para fugir do vício.[/]')
            try:
                dataf = buscar(f'quebra de ofensiva [{dia}]', 'nome', 'ofensiva').fetchall()[-1][1]
                split = dataf.split('/')
                data = datetime.fromisoformat(f'{split[2]}-{split[1]}-{split[0]}')
                delta = datetime.today().date() - data.date()
                if str(delta) == '0:00:00':
                    delta =0
                print(f'[purple]Você tem {str(delta).split()[0]} dias desde da sua ultima quebra de ofensiva.[/]')
            except IndexError:
                if str(delta) == '0:00:00':
                    delta = 0
                print(f'[purple]Você tem {delta} dias desde da sua ultima quebra de ofensiva.[/]')
            input('Aperte ENTER: ')
        except IndexError:
            print('[red bold]Informação não encontrada no banco de dados[/]')
            sleep(3)

    @staticmethod
    def dias_exe():
        ofensivas = []
        dat = datetime.fromisoformat(str(datetime.today().date()).replace('/','-')).date()
        busca = buscar(dat, 'data', 'dias_exe').fetchall()
        if len(busca) == 0:
            insert = banco_('''INSERT INTO dias_exe
            (data)
            VALUES
            (?)''', (f'{dat}',))
        dados = banco_('''SELECT * FROM dias_exe''').fetchall()
        total = 0
        intermediario = 0
        for c in dados:
            if intermediario == 0:
                intermediario = c[0]
            elif (datetime.fromisoformat(c[0]) - datetime.fromisoformat(f'{intermediario}')).days == 1:
                intermediario = c[0]
                total +=1
            else:
                intermediario = c[0]
                ofensivas.append(total)
                total = 0
        ofensivas.append(total)
        return {'ofensiva_atual':total, 'ofensiva_maior':max(ofensivas)}
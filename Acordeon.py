import os

from rich import print
from rich.panel import Panel
import sqlite3
from datetime import datetime, date
from time import sleep
from rich.table import Table


def print_(prompt, color, title_color = None,value=30, return_str = False ):
    if title_color is None:
        title_color = color
    string_ = f'[{color}]-[/]'*value
    string = f'{f"[{title_color}]{prompt}[/]":^{value+ len(title_color)+4}}'
    string__ = f'{string_}\n{string}\n{string_}'
    if return_str:
        return string__
    print(string__)
    return None

def public_interface():
    title = print_('Sistema Acordeon', 'blue', 'purple', 70,return_str=True)
    string = '''[yellow][blue]1[/] - Gatilhos :gun:
[blue]2[/] - Dias que você ficou sem fazer o vicio :fire:
[blue]3[/] - Diário de responsabilidade :book:
[blue]4[/] - Seu XP :green_circle:
[blue]5[/] - Adicionar vícios para ser retirados :prohibited:[/]'''
    everyone = f'{title}\n{string}'
    painel = Panel(everyone, expand=False)
    print(painel)

def create():
    with sqlite3.Connection('dados.db') as banco:
        curso = banco.cursor()
        curso.execute('''CREATE TABLE IF NOT EXISTS gatilhos
(nome TEXT,
solucao TEXT)''')
        curso.execute('''CREATE TABLE IF NOT EXISTS ofensiva 
(nome TEXT,
data DATE)''')
        curso.execute('''CREATE TABLE IF NOT EXISTS diario(
data DATE,
texto TEXT)''')
        curso.execute('''CREATE TABLE IF NOT EXISTS Xp
        (experiencia REAL, nome TEXT)''')
        curso.execute('''CREATE TABLE IF NOT EXISTS vicios
        (nome TEXT, criados DATE)''')
        curso.execute('''CREATE TABLE IF NOT EXISTS dias_exe
        (data DATE)''')

def banco_(prompt, parametro = None):
    with sqlite3.Connection('dados.db') as banco:
        curso = banco.cursor()
        if parametro is None:
            curso.execute(prompt)
        else:
            curso.execute(prompt, parametro)
        return curso

def ninput(prompt):
    while True:
        nome = input(prompt).strip()
        if bool(nome):
            return nome
        print('[red]O nome está vazio![/]')

def buscar(nome,prompt, table):
    dado = banco_(f'''SELECT * FROM {table}
    WHERE {prompt} LIKE ?''', (f'{nome}',))
    return dado

def tabular(prompt, value = 15):
    space = ' '*(value - len(prompt))
    return prompt+space

def super_string(lista):
    string = ''
    for c in  lista:
        substr = ''
        for p in c:
            substr += tabular(p)
        string += f'{substr}\n'
    return string

def all_to_list(fetchall, lista):
    for c in fetchall:
        lista.append(c)

def list_to_panel(c1, c2, fetchall):
    lista = [(c1, c2)]
    all_to_list(fetchall, lista)
    string = super_string(lista)
    painel = Panel(string, expand=False)
    print(painel)
    return len(lista)

def validador(nome, filtro, tabela):
    busca = buscar(nome,filtro, tabela)
    lista = busca.fetchall()
    if len(lista) >0:
        return False
    else:
        return True

def rinput(prompt):
    while True:
        try:
            numero = int(input(prompt))
            return numero
        except ValueError:
            print('[red]Valor invalido. Tente Novamente[/]')

def cinput(prompt):
    while True:
        try:
            calendar = input(prompt)
            datetime.strptime(calendar, '%d/%m/%Y')
            return calendar
        except ValueError:
            print('[red bold]Tente novamente,tente escrever dia/mês/ano[/]')



def limitador(prompt, minimo= 1, maximo=3):
    while True:
        try:
            dados = int(input(prompt))
            if minimo <= dados <= maximo:
                return dados
            else:
                print('Dados fora do limite')
                pass
        except ValueError:
            print('Valor incorreto')
            continue



def experiencia(inp):
    def ini():
        while True:
            inicio = buscar(f'inicio [{inp}]', 'nome', 'ofensiva').fetchall()[0][1]
            istr = datetime.fromisoformat(f'{inicio[6:10]}-{inicio[3:5]}-{inicio[0:2]}').date()
            return istr
    def tod():
        today = date.today()
        return today
    def diferenca():
        delta = tod() - ini()
        dt = delta.days
        return dt
    def quebra():
        quebr = len(buscar('quebra de ofensiva', 'nome', 'ofensiva').fetchall())
        return quebr
    return diferenca() - quebra() + 1

def system():
    create()
    try:
        while True:
            print(f'{Ofensiva().dias_exe()["ofensiva_atual"]} dias de ofensiva :fire:')
            public_interface()
            pergunta = limitador('Escolha um entre as opções: ', maximo=5)
            os.system('cls' if 'nt' else 'clear')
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
            os.system('cls' if 'nt' else 'clear')
    except KeyboardInterrupt:
        print('\n[blue]Adeus![/]')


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
        dat = datetime.fromisoformat(str(datetime.today().date()).replace('/', '-')).date()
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
                total += 1
            else:
                intermediario = c[0]
                ofensivas.append(total)
                total = 0
        ofensivas.append(total)
        return {'ofensiva_atual': total, 'ofensiva_maior': max(ofensivas)}


class Gatilhos:
    @staticmethod
    def salvar():
        while True:
            print('\n'*50)
            painel = Panel('Digite o seu Gatilho', title='Gatilhos')
            print(painel)
            nome = ninput('O nome do gatilho: ')
            if not validador(nome, 'nome', 'gatilhos'):
                print('[red]Tente novamente, nome já inserido.')
            else:
                break
        solucao = input('Digite a solução do problema: ')
        banco_('''INSERT INTO gatilhos
            (nome, solucao)
        Values
            (?, ?)''',
               (f'{nome}', f'{solucao}',))
    @staticmethod
    def busca():
        interface = banco_('''SELECT nome FROM gatilhos''')
        list_to_panel('[blue]Nome[/]', '', interface)
        interface = banco_('''SELECT nome FROM gatilhos''').fetchall() # se eu não fizer a lista dá vazia
        if len(interface) > 0:
            while True:
                nome = ninput('O nome que você quer buscar: ')
                busca_ = buscar(nome,'nome','gatilhos')
                lista = busca_.fetchall()
                tam = list_to_panel('nome', 'solução', lista)
                if tam > 2:
                    try:
                        pergunta = input('deseja continuar: ').strip().upper()[0]
                    except IndexError:
                        pergunta = ''
                    if pergunta == 'N':
                        print('Fim de Busca.')
                        break
                else:
                    string = '''[yellow]1. Você deseja continuar?[/]
    [blue]2. Você deseja atualizar?[/]
    [red bold]3. Você deseja deletar?[/]'''
                    painel = Panel(string)
                    print(painel)
                    escolha = rinput('Escolha um desses valores: ')
                    match escolha:
                        case 1:
                            pass
                        case 2:
                            banco_('''UPDATE gatilhos SET solucao = ?
                            WHERE nome = ?''', (input('Digite uma nova solução: '), lista[0][0]))
                        case 3:
                            print(lista[0][0])
                            banco_('''DELETE FROM gatilhos WHERE nome LIKE ?''', (f'%{lista[0][0]}%',))
                    input('Aperte ENTER: ')
                    break
        else:
            print('[red]O banco de dados está vazio[/]')
            sleep(5)


class Diario:
    @staticmethod
    def escrever():
        data = datetime.today().date()
        fstring = f'{data:%d/%m/%Y}'
        cursor = buscar(fstring, 'data', 'diario').fetchall()
        if len(cursor) > 0:
            lista = cursor
            string = lista[0][1]
            str_a_in = string + input('O que você quer escrever a mais em seu diário?: ')
            banco_('''UPDATE diario SET texto = ?
            WHERE data = ?''', (str_a_in, fstring))
        else:
            banco_(f'''INSERT INTO diario
            (data, texto)
            VALUES
            (?, ?)''', (fstring,input('O que você quer escrever em seu diário?: ')))
            print(fstring)
    @staticmethod
    def ler():
        data = cinput('Digite a data para você ler o que você escreveu no dia: ')
        lista = banco_('''SELECT texto FROM diario 
        WHERE data LIKE ?''', (data,)).fetchall()
        painel = Panel(lista[0][0], expand=False, title=data)
        print(painel)
        input('Aperte ENTER: ')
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

def main():
    system()
if __name__ == '__main__':
    main()
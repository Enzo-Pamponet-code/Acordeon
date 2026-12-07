from rich import print
from rich.panel import Panel
import sqlite3
from datetime import datetime, date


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
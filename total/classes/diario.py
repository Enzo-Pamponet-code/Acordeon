from total.funcoes import *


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
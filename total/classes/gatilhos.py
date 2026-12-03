from total.funcoes import *
from time import sleep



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
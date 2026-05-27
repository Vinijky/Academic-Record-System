alunos = []

class Menu_cadastro():
    def __init__(self):
        pass

    def cadastro(self):
        while True:
            try:
                print('\n------CADASTRO ALUNOS------')
                self.nome = input('\nDigite o nome do aluno: ')
                self.idade = int(input('Digite a idade do aluno: '))

                self.aluno = {'Nome':self.nome,'Idade':self.idade}
                alunos.append(self.aluno)

                continuar_cadastro = input('\nDeseja continuar o cadastro: ').lower()
                if continuar_cadastro == 'sim':
                    continue
                elif continuar_cadastro == 'nao':
                    break
            except:
                print('\n\nErro,verifique respostas.')

class Menu_add():
    def __init__(self):
        pass

    def add(self):
        while True:
            try:
                print('\n\n\n------BOLETIM ALUNO------')
                self.nome_add = input('\nDeseja adionar nota a quem: ')
                for aluno in alunos:
                    if self.nome_add == aluno['Nome']: 
                        self.nota_aluno = int(input('Qual nota deseja adicionar a esse aluno: '))
                        aluno['Nota'] = self.nota_aluno
                        nome_arquivo = f'{aluno['Nome']}.txt'
                        with open(nome_arquivo,'w',encoding = 'utf-8') as txt:
                            obs = input('OBS do aluno: ')
                            txt.write(obs)
                        break
                else:
                    print('\nAluno não encontrado.')
                
                continuar_boletim = input('\nDeseja continuar no boletim: ').lower()
                if continuar_boletim == 'sim':
                    continue
                elif continuar_boletim == 'nao':
                    break
            except:
                print('\n\nErro,verifique respostas.')

class Menu_verificar():
    def __init__ (self):
        pass

    def verificar(self):
        while True:
            try:
                print('\n\n\n------VERIFICAR ALUNO------')
                self.nome_verificar = input('\nDeseja verificar quem: ')
                for aluno in alunos:
                    if self.nome_verificar == aluno['Nome']:
                        print(f'\nNome: {aluno['Nome']}\nIdade: {aluno['Idade']}\nNota: {aluno['Nota']}\n')
                        nome_arquivo = f'{aluno['Nome']}.txt'
                        with open(nome_arquivo,'r',encoding = 'utf-8') as txt:
                            print(f'OBS: {txt.read()}')
                            break
                    else:
                        print('Aluno não encontrado.')

                continuar_verificar = input("\nDeseja verificar mais aluno: ").lower()
                if continuar_verificar == 'sim':
                    continue
                elif continuar_verificar == 'nao':
                    break
            except:
                print('\n\nErro,verifique respostas.')
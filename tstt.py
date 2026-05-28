alunos = []
                                                                                    
from tstttradu import idiomas
def idioma():
    code_idioma = input("\nPara portugues diga 'pt'--- For English say 'en': ").lower()
    l = idiomas.get(code_idioma,idiomas['en'])
    return l

l = idioma()

class Menu_cadastro():
    def __init__(self):
        pass

    def cadastro(self):
        while True:
            try:
                print(l['\n------CADASTRO ALUNOS------'])
                self.nome = input(l['\nDigite o nome do aluno: '])
                self.idade = int(input(l['Digite a idade do aluno: ']))

                self.aluno = {'Nome':self.nome,'Idade':self.idade}
                alunos.append(self.aluno)

                continuar_cadastro = input(l['\nDeseja continuar o cadastro: ']).lower()
                if continuar_cadastro in ['sim','yes']:
                    continue
                elif continuar_cadastro in ['nao','no']:
                    break
            except:
                print(l['\n\nErro,verifique respostas.'])

class Menu_add():
    def __init__(self):
        pass

    def add(self):
        while True:
            try:
                print(l['\n\n\n------BOLETIM ALUNO------'])
                self.nome_add = input(l['\nDeseja adionar nota a quem: '])
                for aluno in alunos:
                    if self.nome_add == aluno['Nome']: 
                        self.nota_aluno = int(input(l['Qual nota deseja adicionar a esse aluno: ']))
                        aluno['Nota'] = self.nota_aluno
                        nome_arquivo = f'{aluno['Nome']}.txt'
                        with open(nome_arquivo,'w',encoding = 'utf-8') as txt:
                            obs = input(l['Observação do aluno: '])
                            txt.write(obs)
                        break
                else:
                    print(l['\nAluno não encontrado.'])
                
                continuar_boletim = input(l['\nDeseja continuar no boletim: ']).lower()
                if continuar_boletim in ['sim','yes']:
                    continue
                elif continuar_boletim in ['nao','no']:
                    break
            except:
                print(l['\n\nErro,verifique respostas.'])

class Menu_verificar():
    def __init__ (self):
        pass

    def verificar(self):
        while True:
            try:
                print(l['\n\n\n------VERIFICAR ALUNO------'])
                self.nome_verificar = input(l['\nDeseja verificar quem: '])
                for aluno in alunos:
                    if self.nome_verificar == aluno['Nome']:
                        print(f'{l['\nNome: ']}{aluno['Nome']}{l['\nIdade: ']}{aluno['Idade']}{l['\nNota: ']}{aluno['Nota']}\n')
                        nome_arquivo = f'{aluno['Nome']}.txt'
                        with open(nome_arquivo,'r',encoding = 'utf-8') as txt:
                            print(f'{l['Observação: ']}{txt.read()}')
                            break
                    else:
                        print(l['\nAluno não encontrado.'])

                continuar_verificar = input(l["\nDeseja verificar mais aluno: "]).lower()
                if continuar_verificar in ['sim','yes']:
                    continue
                elif continuar_verificar in ['nao','no']:
                    break
            except:
                print(l['\n\nErro,verifique respostas.'])
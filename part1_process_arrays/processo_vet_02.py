import platform
import subprocess

def os ():  #Função que verifica e retorna qual o SO

    return platform.system()
#Fim-os

def lista_processos(name):

    comando:str=''

    #Atribuindo comando de listagem de acordo com o SO
    if name == 'Linux':
        comando = 'ps -ef'
        exec_processo(comando)
    elif name == 'Windows':
        comando = 'TASKLIST /FO TABLE'
        exec_processo(comando)
    #Fim-verifição
#Fim-lista

def kill_PID (name , pid):
    
    comando:str=''

    #Atribuindo o comando de kill por PID de acordo com o SO
    if name == 'Linux':
        comando = 'kill -9 ' + pid
        exec_processo(comando)
    elif name == 'Windows':
        comando = 'TASKKILL /PID ' + pid
        exec_processo(comando)
    #Fim-verificação
#Fim-kill

def kill_name(name , proc_name):

    comando:str=''

    #Atribuindo o comando de kil por nome do processo de acordo com o SO
    if name == 'Linux':
        comando = 'pkill -f ' + proc_name
        exec_processo(comando)
    elif name == 'Windows':
        comando = 'TASKKILL /IM ' + proc_name
        exec_processo(comando)
    #Fim-verificação
#Fim-kill 

def exec_processo(processo):

    vet_proc:str=[]
    vet_proc = processo.split(' ') #Separando o proceso 
    subprocess.run (vet_proc)
#Fim-exec

def main():

    os_name:str=''
    option:int=0
    pid:str=''
    nome_processo:str=''

    os_name = os()

    #Entrada será solicitade até que o usuário encerre
    while option != 9:

        option = int(input('Escolha uma opção (1 , 2 , 3 ), para encerrar a aplicação escolha (9): '))

        #Verificando a escolha
        match option:
            case 1:
                #('exibir os processos ativos,exibir os processos ativos')
                lista_processos(os_name)
            case 2: 
                #('para matar por PID,')
                pid = input('Insira o PID: ')
                kill_PID(os_name, pid)
            case 3: 
                #('para matar por nome')
                nome_processo = input('Insira o nome do processo:')
                kill_name(os_name, nome_processo)
            case 9:
                print('Encerrando a aplicação...')
                break
            case _:
                print('Opção inválida. ')
        #Fim-match
    #Fim-loop
#Fim-main

if __name__=="__main__":
    main()
#Fim
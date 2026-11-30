import platform
import subprocess

def prop_os():
    system:str=''

    system = platform.system()

    return system # Retorna o nome do OS
#Fim

def process_ping():
    os_name:str=''
    process_array:str = []
    process:str=''
    output:str=''
    line:str=''

    #Descobrindo OS
    os_name = prop_os()
    print(os_name)


    #Verificando o OS
    if (os_name == 'Linux'):

        process = 'ping -4 -c 10 www.google.com.br'

        process_array = process.split(' ') #Divide string com espaços
        output = subprocess.Popen(process_array, stdout= subprocess.PIPE) #Executa o processo
        line = output.stdout.readline().decode('utf-8' , errors = 'ignore') #Leitura de cada linha

        #Loop enquanto a linha não for vazia
        while(line != ''):
            if ('avg' in line):
                
                #Particionando a linha
                parte = line.split('=')
                dados = parte[1]
                valores = dados.split('/')
                media = valores [1]

                print(media)

            #Lendo próxima linha
            line = output.stdout.readline().decode('utf-8', errors='ignore')
            #Fim-verificação da linha
        #Fim-loop
    elif (os_name == 'Windows'):

        process = 'ping -4 -n 10 www.google.com.br'

        process_array = process.split(' ')   #Divide string com espaços
        output = subprocess.Popen(process_array, stdout= subprocess.PIPE) #Executa o processo
        line = output.stdout.readline().decode('utf-8' , errors = 'ignore') #Leitura de cada linha

        #Loop enquanto a linha não for vazia
        while(line != ''):
            if ('Média' in line):

                #Particionando a linha
                parte = line.split('=')
                media = parte [1]

                print(media)
            #Fim-verificação
            
            #Lendo próxima linha
            line = output.stdout.readline().decode('utf-8', errors='ignore')
            #Fim-verificação da linha        
        #Fim-loop
    #Fim-verificação
#Fim

def main():

    process_ping()
#Fim-main
if __name__=="__main__":
    main()
#Fim
#1. Criar e coletar um vetor [50] inteiro. Calcular e exibir:
    #a. A média dos valores entre 10 e 200;
    #b. A soma dos números ímpares.

def main():
    vet:int=[0]*50
    i:int=0
    soma_impar:int=0
    quant_i:int=0
    soma_media:int=0
    media:float=0.0

    for i in range(50):
        vet[i] = int(input('Insira um valor entre 10 e 200: '))

        if vet[i] >= 10 and vet[i] <= 200:
            soma_media += vet[i]
            quant_i += 1
        #Fim-condição

        if vet[i] % 2 != 0:
            soma_impar += vet[i]
        #Fim-condição
    #Fim-loop

    media = soma_media/quant_i
    print(f'A média desses valores é igual a {media:.2f}, a soma dos valores ímpares é igual a {soma_impar}')
if __name__=="__main__":
    main()
#Fim
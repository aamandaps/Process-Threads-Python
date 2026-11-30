#Criar e coletar um vetor [100] inteiro e exibir:
    #a. O maior e o menor valor;
    #b. A média dos valores.

def main():
    vet:int=[0]*100
    i:int=0
    maior:int=0
    menor:int=0
    quant_i:int=0
    soma:int=0
    media:float=0.0

    #Valores de comparação
    vet[i] = int(input('Digite um número: '))
    maior = vet [i]
    menor = vet[i]

    for i in range (99):

        vet[i] = int(input('Digite um número: '))

        if vet[i] < menor:
            menor = vet[i]
        #Fim-comparação

        if vet[i] > maior:
            maior = vet[i]
        #Fim-comparação

        soma += vet[i]
        quant_i += 1 
    #Fim-loop

    media = soma/quant_i

    print(f'O maior valor é {maior} e menor valor é {menor}, a média de todos os valores é igual {media}')

if __name__=="__main__":
    main()
#Fim
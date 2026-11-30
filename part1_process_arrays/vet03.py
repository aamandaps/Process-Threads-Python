#Criar e coletar em um vetor [30] real e calcular e exibir:
    #a. A média do grupo;
    #b. A quantidade de notas acima do grupo;
    #c. As posições dos valores abaixo da média do grupo.

def main():
    vet:float=[0.0]*30
    i:int=0
    soma:int=0
    quant_n:int=0
    media:float=0.0

    for i in range (30):
        vet[i] = int(input('Insira uma nota: '))

        soma += vet[i]
    #Fim-loop para coletar os valores

    media = soma/30
    print(f'A média é {media:.2f}')

    for i in range (30):
        
        if vet[i] > media:
            quant_n += 1
        elif vet[i] < media:
            print(f'Posição da nota abaixo da méida: {i}')
        #Fim-condição
    #Fim-loop que percorre o vetor
    print(f'A quantidade de notas acima da média foi: {quant_n}')


if __name__=="__main__":
    main()
#Fim
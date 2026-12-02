'024'
'Crie um programa que leia dois valores e mostre um menu na tela:'

'[ 1 ] somar'
'[ 2 ] multiplicar'
'[ 3 ] maior'
'[ 4 ] novos números (permite digitar dois novos números!)'
'[ 5 ] sair do programa'

'Seu programa deverá realizar a operação solicitada em cada caso e continuar mostrando o menu até '
'o usuário escolher a opção 5 (sair).'
from time import sleep
n = True
n1 = 0
n2 = 0
while n == True :
    o = int(input("Escolha uma das opções\n'[ 1 ] somar'\n'[ 2 ] multiplicar'\n'[ 3 ] maior'\n'[ 4 ] novos números (permite digitar dois novos números!)'\n'[ 5 ] sair do programa'\n"))
    
    if o == 1 :
        n1 = float(input("Digite um número : "))
        n2 = float(input("Digite outro número : "))
        print(f"Sua soma é igual : {n1+n2}")
    elif o == 2 :
        n1 = float(input("Digite um número : "))
        n2 = float(input("Digite outro número : "))
        print(f"Sua multiplicação é igual : {n1*n2}")
    elif o == 3 :
        n1 = float(input("Digite um número : "))
        n2 = float(input("Digite outro número : "))
        if n1 > n2 :
            print(f"O número : {n1} é maior ")
        elif n2 > n1: 
            print(f"O número : {n2} é maior")
        else :
            print("Os números são iguais")
    elif o == 4 :
        print("")
    elif o== 5 :
        print("Fim")
        n = False
    else : 
        print("Ocorreu algum erro")
    sleep(2)
    
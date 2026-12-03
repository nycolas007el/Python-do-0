'030'
'Faça um programa que jogue par ou ímpar com o computador!'

'O jogo só será interrompido quando o jogador PERDER (usando break!), mostrando o total de vitórias'
'consecutivas que ele conquistou no final do jogo.'

import random

n = True
v = 0
while n == True :
    n1 = int(input("Digite um número : "))
    n2 = random.randint(0,10)
    n3 = n1+n2
    if n3 %2 == 0 : 
        print("Você ganhou ")
        v += 1
    else : 
        print("Você perdeu")
        break
print(f"Você ganhou : {v} vezes")
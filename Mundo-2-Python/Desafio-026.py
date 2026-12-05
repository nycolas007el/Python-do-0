"""
026
Refaça o Desafio 016, lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros
termos da progressão usando a estrutura while!
"""
from time import sleep
n1 = int(input("Digite o primeiro termo da PA : "))
n2 = int(input("Digite a razão da PA : "))

n = 10

while n>1 :
    if n == 10 :
        print(n1)
    n1 +=n2
    sleep(1)
    print(n1)
    n-=1
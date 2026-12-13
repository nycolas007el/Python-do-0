"""
027
Faça um programa que tenha uma função chamada contador(), que receba três parâmetros: inicio, fim e
passo, e realize a contagem!
Seu programa tem que realizar três contagens através da função criada:

De 1 até 10, de 1 em 1.
De 10 até 0, de 2 em 2 (regressiva!).
Uma contagem personalizada (o usuário digita inicio, fim e passo!).
"""


def contador(num1, num2, num3):
    if num3 < 0:
        print(num2)
        while num1 < num2:
            num2 += num3
            print(num2)
    elif num3 > 0:
        print(num1)
        while num1 < num2:
            num1 += num3
            print(num1)
    else:
        print("Erro seu número 'passo' é 0")


i = int(input("Digite seu número de inicio : "))
f = int(input("Digite seu número de fim : "))
p = int(input("Digite o número passo : "))
contador(i, f, p)

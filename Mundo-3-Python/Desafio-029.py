"""
029
Faça um programa que tenha uma lista chamada numeros e duas funções: sorteia() e somaPar():

A função sorteia(lista) vai sortear 5 números (entre 1 e 10) e vai colocá-los dentro da lista!
A função somaPar(lista) vai mostrar a soma entre todos os valores PARES sorteados pela função anterior!
"""
import random
def sorteia(numeros) :
    for c in range(0,5,1):
        numeros.append(random.randint(1,10))
    print("--"*15)
    print(numeros)
    print("--"*15)
def somaPar(numeros) :
    p = 0
    for c in range(0,5,1) : 
        if numeros[c] % 2 == 0 :
            p+=numeros[c]
    print("--"*15)
    print(p)
    print("--"*15)
numeros = []
sorteia(numeros)
somaPar(numeros)
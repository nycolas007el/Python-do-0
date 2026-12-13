"""
029
Faça um programa que tenha uma lista chamada numeros e duas funções: sorteia() e somaPar().
A função sorteia() sorteia 5 números entre 1 e 10 para dentro da lista, e somaPar() mostra a soma
entre todos os valores pares sorteados.
"""
from random import randint


def sorteia(lista):
    for _ in range(0, 5):
        lista.append(randint(1, 10))
    print("-" * 35)
    print(f"Valores sorteados: {lista}")
    print("-" * 35)


def somaPar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma += valor
    print(f"Somando os valores pares de {lista}, temos {soma}.")
    print("-" * 35)


numeros = []
sorteia(numeros)
somaPar(numeros)

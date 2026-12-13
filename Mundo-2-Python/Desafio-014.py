"""
014
Refaça o Desafio 009 da Tabuada, mostrando a tabuada de um número que o
usuário escolher, utilizando um laço for.
"""
numero = int(input("Digite um número para ver sua tabuada: "))
for cont in range(1, 11):
    print(f"{numero} x {cont:2} = {numero * cont}")

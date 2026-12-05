"""
014
Refaça o Desafio 009 da Tabuada, mostrando a tabuada de um número que o
usuário escolher, só que agora utilizando um laço for!
"""

n1 = int(input("Digite um número "))

for c in range(1, 11, 1) :
    print(f"{n1} x {c} = {n1*c}")
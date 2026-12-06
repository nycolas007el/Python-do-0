"""
015
Crie um programa que declare uma matriz de dimensão 3x3 e preencha com valores lidos pelo teclado.
No final, mostre a matriz na tela, com a formatação correta (3 linhas e 3 colunas alinhadas!).
"""
a = [[],[],[]]
while True:
    n = int(input("Digite o caractere [1,1] : ")),int(input("Digite o caractere [1,2] : ")),int(input("Digite o caractere [1,3] : "))
    a[0]=n
    n = int(input("Digite o caractere [2,1] : ")),int(input("Digite o caractere [2,2] : ")),int(input("Digite o caractere [2,3] : "))
    a[1]=n
    n = int(input("Digite o caractere [3,1] : ")),int(input("Digite o caractere [3,2] : ")),int(input("Digite o caractere [3,3] : "))
    a[2]=n
    break

print(a[0])
print(a[1])
print(a[2])
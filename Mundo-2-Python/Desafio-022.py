"""
022
Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores M ou F.
Caso esteja errado, peça a digitação novamente até ter um valor correto!
"""
r = 's'
n = ''
while r == 's' :
    n = str(input("Digite um sexo (M ou F) : ")).upper()
    if n != 'M' or n !='F' :
        print("invalido")
    else :
        print("Correto")
        r = 'n'

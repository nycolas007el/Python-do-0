"""
035
Desenvolva um programa que leia o comprimento de três retas e diga ao
usuário se elas podem ou não formar um triângulo.
"""
n1 = float(input("Digite o valor de uma reta : ")) 
n2 = float(input("Digite o valor de outra reta : "))
n3 = float(input("Digite o valor de mais uma reta : "))
if n1 + n2 > n3 and n3 + n1 > n2 and n3 + n2 > n1:
    print("As retas podem formar um triangulo")
else :
    print("As retas não formam um triangulo")
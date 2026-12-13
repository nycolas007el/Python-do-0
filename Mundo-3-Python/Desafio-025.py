"""
025
Faça um programa que tenha uma função chamada area(), que receba as dimensões de um terreno retangular 
(largura e comprimento) e mostre a área do terreno.

Exemplo:

text
 Controle de Terrenos
----------------------
LARGURA (m): 4.5
COMPRIMENTO (m): 8
A área de um terreno 4.5x8.0 é de 36.0m².
"""
def area(larg,comp):
    print("     Controle de Terrenos")
    print("--"*15)
    print(f"Aréa de {larg} x {comp} = a {larg*comp}m² ")
    print("--"*15)

n = float(input("Digite a largura da área : "))
m = float(input("Digite o comprimento da área : "))

area(n,m)
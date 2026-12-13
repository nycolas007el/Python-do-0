"""
025
Faça um programa que tenha uma função chamada area(), que receba as dimensões de um terreno
retangular (largura e comprimento) e mostre a área do terreno.
"""


def area(largura, comprimento):
    print("     Controle de Terrenos")
    print("-" * 30)
    print(f"A área de um terreno {largura:.2f} x {comprimento:.2f} é de {largura * comprimento:.2f}m².")
    print("-" * 30)


larg = float(input("Largura do terreno (m): "))
comp = float(input("Comprimento do terreno (m): "))
area(larg, comp)

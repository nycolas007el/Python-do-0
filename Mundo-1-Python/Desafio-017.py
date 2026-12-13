"""
017
Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo
retângulo. Calcule e mostre o comprimento da hipotenusa.
"""
import math

cateto_adjacente = float(input("Comprimento do cateto adjacente: "))
cateto_oposto = float(input("Comprimento do cateto oposto: "))
hipotenusa = math.hypot(cateto_oposto, cateto_adjacente)
print(f"A hipotenusa vai medir {hipotenusa:.2f}.")

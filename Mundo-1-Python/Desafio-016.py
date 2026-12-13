"""
016
Crie um programa que leia um número Real qualquer pelo teclado e mostre na tela a sua porção inteira.
"""
import math

numero = float(input("Digite um número real: "))
print(f"O valor digitado foi {numero} e a sua porção inteira é {math.trunc(numero)}.")

"""
016
Desenvolva um programa que leia o primeiro termo e a razão de uma PA.
No final, mostre os 10 primeiros termos dessa progressão.
"""

n1 = int(input("Digite o primeiro termo da PA : "))
n2 = int(input("Digite a razão da PA : "))

for c in range(0, 10,1) :
    print(n1+(c)*n2)

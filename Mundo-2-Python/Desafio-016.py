"""
016
Desenvolva um programa que leia o primeiro termo e a razão de uma PA.
No final, mostre os 10 primeiros termos dessa progressão.
"""
primeiro = int(input("Primeiro termo da PA: "))
razao = int(input("Razão da PA: "))

for cont in range(0, 10):
    print(primeiro + (cont * razao), end=" -> ")
print("ACABOU!")

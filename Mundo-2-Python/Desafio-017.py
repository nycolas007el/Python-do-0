"""
017
Faça um programa que leia um número inteiro e diga se ele é ou não um NÚMERO PRIMO.
"""
numero = int(input("Digite um número: "))
total_divisores = 0

for cont in range(1, numero + 1):
    if numero % cont == 0:
        total_divisores += 1

print(f"O número {numero} foi divisível {total_divisores} vezes.")
if total_divisores == 2:
    print("E por isso ele É PRIMO!")
else:
    print("E por isso ele NÃO É PRIMO!")

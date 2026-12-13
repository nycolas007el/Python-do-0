"""
020
Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o
menor peso lidos.
"""
maior = 0
menor = 0

for cont in range(1, 6):
    peso = float(input(f"Peso da {cont}ª pessoa (Kg): "))
    if cont == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso

print(f"\nO maior peso lido foi {maior:.1f}Kg.")
print(f"O menor peso lido foi {menor:.1f}Kg.")

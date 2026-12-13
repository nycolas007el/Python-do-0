"""
015
Desenvolva um programa que leia seis números inteiros digitados pelo usuário.
Calcule e mostre a soma apenas daqueles que forem PARES.
"""
soma = 0
for cont in range(1, 7):
    numero = int(input(f"Digite o {cont}º valor: "))
    if numero % 2 == 0:
        soma += numero
print(f"A soma dos números pares digitados foi {soma}.")

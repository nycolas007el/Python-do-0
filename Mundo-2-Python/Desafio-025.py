"""
025
Faça um programa que leia um número qualquer e mostre o seu fatorial.
"""
numero = int(input("Digite um número para calcular seu fatorial: "))
cont = numero
fatorial = 1

while cont > 0:
    fatorial *= cont
    cont -= 1

print(f"O fatorial de {numero}! é {fatorial}.")

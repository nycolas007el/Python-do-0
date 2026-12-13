"""
011
Crie um programa que leia vários números e os coloque em uma lista. Depois crie duas listas
extras contendo apenas os pares e os ímpares digitados, respectivamente, e mostre as três listas.
"""
numeros = []
pares = []
impares = []

while True:
    numeros.append(int(input("Digite um número: ")))
    resp = input("Deseja continuar? [S/N] ").strip().upper()
    if resp == "N":
        break

for valor in numeros:
    if valor % 2 == 0:
        pares.append(valor)
    else:
        impares.append(valor)

print(f"\nLista completa: {numeros}")
print(f"Lista de pares: {pares}")
print(f"Lista de ímpares: {impares}")

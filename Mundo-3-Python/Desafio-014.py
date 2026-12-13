"""
014
Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma única
lista que mantenha separados os valores pares e ímpares, exibidos em ordem crescente.
"""
numeros = [[], []]

for cont in range(1, 8):
    valor = int(input(f"Digite o {cont}º valor: "))
    if valor % 2 == 0:
        numeros[0].append(valor)
    else:
        numeros[1].append(valor)

numeros[0].sort()
numeros[1].sort()

print(f"\nOs valores pares digitados foram: {numeros[0]}")
print(f"Os valores ímpares digitados foram: {numeros[1]}")

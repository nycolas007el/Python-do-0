"""
007
Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
No final, mostre a lista completa, o maior e o menor valor e suas respectivas posições.
"""
valores = []
for cont in range(0, 5):
    valores.append(int(input(f"Digite um valor para a posição {cont}: ")))

maior = max(valores)
menor = min(valores)

print(f"\nVocê digitou os valores: {valores}")
print(f"O maior valor digitado foi {maior} nas posições: ", end="")
for pos, valor in enumerate(valores):
    if valor == maior:
        print(f"{pos + 1}... ", end="")

print(f"\nO menor valor digitado foi {menor} nas posições: ", end="")
for pos, valor in enumerate(valores):
    if valor == menor:
        print(f"{pos + 1}... ", end="")
print()

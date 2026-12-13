"""
003
Crie um programa que gere cinco números aleatórios e os coloque em uma tupla.
Depois, mostre a listagem de números gerados, o menor e o maior valor.
"""
from random import randint

numeros = (
    randint(1, 10), randint(1, 10), randint(1, 10),
    randint(1, 10), randint(1, 10),
)

print("Os valores sorteados foram: ", end="")
for num in numeros:
    print(f"{num} ", end="")
print(f"\nO maior valor sorteado foi {max(numeros)}.")
print(f"O menor valor sorteado foi {min(numeros)}.")

"""
016
Aprimore o Desafio 015, mostrando também:
- A soma de todos os valores pares digitados.
- A soma dos valores da terceira coluna.
- O maior valor da segunda linha.
"""
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
soma_pares = 0
soma_coluna_3 = 0
maior_linha_2 = 0

for linha in range(0, 3):
    for coluna in range(0, 3):
        matriz[linha][coluna] = int(input(f"Digite um valor para [{linha}, {coluna}]: "))

print("-=" * 15)
for linha in range(0, 3):
    for coluna in range(0, 3):
        print(f"[{matriz[linha][coluna]:^5}]", end="")
        if matriz[linha][coluna] % 2 == 0:
            soma_pares += matriz[linha][coluna]
    print()

for linha in range(0, 3):
    soma_coluna_3 += matriz[linha][2]

for coluna in range(0, 3):
    if coluna == 0 or matriz[1][coluna] > maior_linha_2:
        maior_linha_2 = matriz[1][coluna]

print("-=" * 15)
print(f"A soma dos valores pares é: {soma_pares}")
print(f"A soma dos valores da terceira coluna é: {soma_coluna_3}")
print(f"O maior valor da segunda linha é: {maior_linha_2}")

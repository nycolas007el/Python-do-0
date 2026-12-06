"""
016
Aprimore o Desafio 015, mostrando no final também:

A soma de todos os valores pares digitados.
A soma dos valores da terceira coluna (matriz[0][2] + matriz[1][2] + matriz[2][2], usando um
for l in range(0, 3):).
O maior valor da segunda linha (analisando matriz[1][c]).
"""

a = [[], [], []]
while True:
    n = (
        int(input("Digite o caractere [1,1] : ")),
        int(input("Digite o caractere [1,2] : ")),
        int(input("Digite o caractere [1,3] : ")),
    )
    a[0] = n
    n = (
        int(input("Digite o caractere [2,1] : ")),
        int(input("Digite o caractere [2,2] : ")),
        int(input("Digite o caractere [2,3] : ")),
    )
    a[1] = n
    n = (
        int(input("Digite o caractere [3,1] : ")),
        int(input("Digite o caractere [3,2] : ")),
        int(input("Digite o caractere [3,3] : ")),
    )
    a[2] = n
    break
s = 0
for c in a[0]:
    if c % 2 == 0:
        s += c
for c in a[1]:
    if c % 2 == 0:
        s += c
for c in a[2]:
    if c % 2 == 0:
        s += c
st = a[0][2] + a[1][2] + a[2][2]
b = 0
p = 0
for c in a[1]:
    if p == 0:
        b = c
        p += 1
    elif b < c:
        b = c

print(f"Soma dos valores pares : {s}\nSoma de todos os números na coluna 3 : {st}\nMaior valor da segunda linha : {b}")
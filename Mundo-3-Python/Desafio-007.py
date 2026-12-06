"""
007
Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
No final, mostre:

A lista completa digitada.
Qual foi o maior valor digitado e em qual(is) posição(ões) ele apareceu.
Qual foi o menor valor digitado e em qual(is) posição(ões) ele apareceu.
"""


n = [int(input("Digite um número : ")), int(input("Digite um número : ")), int(input("Digite um número : ")), int(input("Digite um número : ")), int(input("Digite um número : "))]
p = min(n)
P = max(n)
m = 0
while m < 5 :
    print(f"{n[m]}")
    m+=1
for c in range(0,5,1):
    if n[c] == p :
        print(f"O menor número {p} aparece na posição {c+1}")
    if n[c] == P :
        print(f"O maior número {P} aparece na posição {c+1}")
"""
013
Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista composta 
(ex: [['Ana', 65], ['Pedro', 95], ...]).
No final, mostre:

Quantas pessoas foram cadastradas (len(princ)).
Uma listagem com as pessoas mais pesadas (quem atingiu o maior peso).
Uma listagem com as pessoas mais leves (quem atingiu o menor peso).
"""
a = []
b = []
c = []
p = 0 
while True :
    n = str(input("Digite um nome : ")),int(input("Digite um peso : "))
    a.append(n)

    if p == 0:
        p+=1
        b.append(n[1])
        c.append(n[1])

    elif n[1] > b[0] :
        b[0] = n[1]

    elif n[1] < c[0] :
        c[0] = n[1]

    m = str(input("Deseja continuar?(S/N) ? : "))
    if m.upper() == 'N': 
        break

print(f"Quantidade de cadastros : {len(a)}")
print(f"O maior peso foi {b[0]}Kg. Peso de: ", end="")
for p in a:
    if p[1] == b[0]:
        print(f"[{p[0]}] ", end="")
print(f"\nO menor peso foi {c[0]}Kg. Peso de: ", end="")
for p in a:
    if p[1] == c[0]:
        print(f"[{p[0]}] ", end="")
print()

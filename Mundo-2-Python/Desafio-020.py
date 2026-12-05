"""
020
Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o
menor peso lidos.
"""

n = 0
M = 0
m = 0
for c in range(0, 5, 1) :
    n = float(input("Digite um peso : "))
    if c == 0 :
        M = n
        m = n
    else :
        if n >= M :
            M = n
        if n <= m :
            m = n

print(f"\nO maior peso é : {M}\nO menor peso é : {m}")
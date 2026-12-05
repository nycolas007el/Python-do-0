"""
025
Faça um programa que leia um número qualquer e mostre o seu fatorial.
"""
n = int(input("Digite um número : "))
N = n -1
while N!=0 :
    n *= N
    N-= 1
print(f"O fatorial do seu número é esse : {n}")
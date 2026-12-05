"""
027
Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o
primeiro e o último nome separadamente.
"""
n1 = str(input("Digite seu nome completo : "))
n = n1.split()
print(f"Seu primeiro nome é : {n[0]}\nSeu ultimo nome é : {n[-1]}")
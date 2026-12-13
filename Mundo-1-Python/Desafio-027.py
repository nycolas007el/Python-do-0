"""
027
Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o
primeiro e o último nome separadamente.
"""
nome_completo = input("Digite seu nome completo: ").strip()
partes = nome_completo.split()
print(f"Seu primeiro nome é: {partes[0]}")
print(f"Seu último nome é: {partes[-1]}")

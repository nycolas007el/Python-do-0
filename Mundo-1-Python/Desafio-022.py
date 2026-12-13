"""
022
Crie um programa que leia o nome completo de uma pessoa e mostre:
- O nome com todas as letras maiúsculas.
- O nome com todas as letras minúsculas.
- Quantas letras ao todo (sem considerar os espaços).
- Quantas letras tem o primeiro nome.
"""
nome = input("Digite o seu nome completo: ").strip()
print(f"Seu nome em maiúsculas é: {nome.upper()}")
print(f"Seu nome em minúsculas é: {nome.lower()}")
print(f"Seu nome tem ao todo {len(nome) - nome.count(' ')} letras.")
dividido = nome.split()
print(f"Seu primeiro nome é {dividido[0]} e ele tem {len(dividido[0])} letras.")

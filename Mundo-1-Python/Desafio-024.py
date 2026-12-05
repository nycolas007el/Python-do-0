"""
024
Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO".
"""
n1 = str(input("Digite o nome de uma cidade : "))
print(f"Sua cidade começa com o nome Santo? : {n1 [0:5].upper()=='SANTO'}")

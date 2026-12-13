"""
019
Crie um programa que leia o ano de nascimento de sete pessoas.
No final, mostre quantas pessoas ainda não atingiram a maioridade e
quantas já são maiores (considere 18 anos).
"""
from datetime import date

ano_atual = date.today().year
total_menores = 0
total_maiores = 0

for cont in range(1, 8):
    ano_nasc = int(input(f"Em que ano a {cont}ª pessoa nasceu? "))
    idade = ano_atual - ano_nasc
    if idade >= 18:
        total_maiores += 1
    else:
        total_menores += 1

print(f"\nAo todo tivemos {total_maiores} pessoas maiores de idade.")
print(f"E também tivemos {total_menores} pessoas menores de idade.")

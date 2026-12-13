"""
004
Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade,
se ele ainda vai se alistar, se é a hora exata ou se já passou do tempo do alistamento.
"""
from datetime import date

ano_atual = date.today().year
ano_nasc = int(input("Ano de nascimento: "))
idade = ano_atual - ano_nasc

print(f"Quem nasceu em {ano_nasc} tem {idade} anos em {ano_atual}.")
if idade < 18:
    saldo = 18 - idade
    print(f"Ainda faltam {saldo} anos para o alistamento.")
    print(f"Seu alistamento será em {ano_atual + saldo}.")
elif idade == 18:
    print("Você tem que se alistar IMEDIATAMENTE!")
else:
    saldo = idade - 18
    print(f"Você já deveria ter se alistado há {saldo} anos.")
    print(f"Seu alistamento foi em {ano_atual - saldo}.")

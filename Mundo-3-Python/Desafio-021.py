"""
021
Crie um programa que leia nome, ano de nascimento e carteira de trabalho (CTPS) e cadastre-os
(com idade) em um dicionário. Se a CTPS for diferente de 0, leia também ano de contratação,
salário e calcule com quantos anos a pessoa vai se aposentar (35 anos de contribuição).
"""
from datetime import datetime

dados = {}
dados["nome"] = input("Nome: ").strip()
ano_nasc = int(input("Ano de nascimento: "))
dados["idade"] = datetime.now().year - ano_nasc
dados["ctps"] = int(input("Carteira de Trabalho (0 não tem): "))

if dados["ctps"] != 0:
    dados["contratacao"] = int(input("Ano de contratação: "))
    dados["salario"] = float(input("Salário: R$ "))
    dados["aposentadoria"] = dados["idade"] + ((dados["contratacao"] + 35) - datetime.now().year)

print("-=" * 20)
for chave, valor in dados.items():
    if chave == "salario":
        print(f"  - {chave} tem o valor R$ {valor:.2f}")
    else:
        print(f"  - {chave} tem o valor {valor}")

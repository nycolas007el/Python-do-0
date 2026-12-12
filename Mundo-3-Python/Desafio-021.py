"""
021
Crie um programa que leia nome, ano de nascimento e carteira de trabalho (CTPS) e cadastre-os (com idade!) 
em um dicionário:

Se por acaso a CTPS for diferente de ZERO (!= 0), o dicionário receberá também o ano de contratação e o 
salário.
Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar (considere 35 anos de 
contribuição a partir do ano de contratação!)

💡 Dica de Ouro:

Use from datetime import datetime e pegue o ano atual com datetime.now().year.
Idade atual: dados['idade'] = datetime.now().year - nasc
Idade de aposentadoria: dados['aposentadoria'] = dados['idade'] + ((dados['contratacao'] + 35) - 
datetime.now().year)
No final, mostre tudo com for k, v in dados.items():!
"""
from datetime import datetime
m = {}
m['nome'] =  str(input("Digite seu nome : "))
p = int(input("Digite ano de nascimento : "))
m['idade'] = datetime.now().year - p
m['carteira'] = int(input("Digite sua carteira de trabalho : "))
if m['carteira'] != 0 :
    m['data_c'] = int(input("Digite o seu ano de contratação : "))
    m['salario'] = float(input("Digite seu sálario : "))
    m['aposentadoria'] = m['idade'] + ((m['data_c']+35)-datetime.now().year)
for k, v in m.items():
    print(f"{k} : {v}")

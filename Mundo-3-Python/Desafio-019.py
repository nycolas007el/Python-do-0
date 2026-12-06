"""
019
Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário:

Se média ≥ 7.0 : 'Aprovado'
Se 5.0 ≤ média < 7.0 : 'Recuperação'
Senão: 'Reprovado'

No final, mostre o conteúdo da estrutura na tela usando for k, v in aluno.items():!
"""

f = {}
f['nome'] = str(input("Digite um nome : "))
f['media'] = float(input(f"Digite a média de {f['nome']} : "))
if f['media']>=7 :
    f['estado'] = 'Aprovado'
elif f['media']<7 and f['media']>=5 :
    f['estado'] = 'Recuperação'
else :
    f['estado'] = 'Reprovado'
print("-"*20)
for k,v in f.items():
    print(f"-{k} é igual a {v}")
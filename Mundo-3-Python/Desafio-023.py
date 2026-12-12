"""
023
Crie um programa que leia nome, sexo (M/F) e idade de várias pessoas, guardando os dados de cada pessoa 
em um dicionário e todos os dicionários em uma lista (galera.append(pessoa.copy())).
No final, mostre:

Quantas pessoas foram cadastradas (len(galera)).
A média de idade do grupo.
Uma lista com todas as mulheres cadastradas.
Uma lista com todas as pessoas com idade acima da média.
"""

l = []
d = {}
r = []
t = []
s = 0
while True : 
    d['nome'] = str(input("Digite o nome de uma pessoa : "))
    d['sexo'] = str(input("Digite seu sexo (M/F) : ")).upper()
    d['idade'] = int(input("Digite sua idade : "))
    if d['sexo'] == 'F' :
        r.append(d.copy())
    s += d['idade']
    l.append(d.copy())
    d.clear()
    c = str(input("deseja continuar (S/N)?")).upper()
    if c == 'N' : 
        break
p = s / len(l)
print("-="*20)
print(f"Quantidade de pessoas na lista : {len(l)}")
print(f"Média de idade {p}")
print(f"Lista com as mulheres : {r}")
for pessoa in l :
    if pessoa['idade'] > p : 
        t.append(pessoa)
print(f"Pessoas com idade acima da média : {t}")
print("-="*20)
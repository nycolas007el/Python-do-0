"""
022
Crie um programa que gerencie o aproveitamento de um jogador de futebol:

Leia o nome do jogador e quantas partidas ele jogou.
Depois, leia a quantidade de gols feitos em cada partida (guardando numa lista partidas = []).
No final, guarde tudo em um dicionário, incluindo o total de gols feitos durante o campeonato
(sum(partidas)!).
Mostre os dados com .items() e depois detalhe partida por partida (Na partida 1, fez X gols...).
"""

m = str(input("Digite o nome do jogador : ")), int(input("Digite a quantidade de partidas jogadas : "))
n = 1
p = []
while m[1] >= n:
    p.append(int(input(f"Digite a quantidade de gols na partida {n} : ")))
    n += 1
d = {}
d['nome'] = m[0]
d['gols'] = p[:]
d['total'] = sum(p)
print("-=" * 20)
for k, v in d.items():
    print(f"{k} : {v}")
print("-=" * 20)
print(f"O jogador {d['nome']} jogou {len(d['gols'])} partidas.")
for i, g in enumerate(d['gols']):
    print(f"   => Na partida {i + 1}, fez {g} gols.")
print(f"Foi um total de {d['total']} gols.")
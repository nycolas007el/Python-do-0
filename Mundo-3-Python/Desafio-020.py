"""
020
Crie um programa onde 4 jogadores joguem um dado (randint(1, 6)) e tenham resultados aleatórios.
Guarde esses resultados em um dicionário (ex: {'jogador1': ..., 'jogador2': ..., 'jogador3': ..., 
'jogador4': ...}).
No final, coloque esse dicionário em ordem (do maior para o menor!), sabendo que o vencedor tirou 
o maior número no dado!
"""
from random import randint
from time import sleep
from operator import itemgetter

jogo = {
    'jogador1': randint(1, 6),
    'jogador2': randint(1, 6),
    'jogador3': randint(1, 6),
    'jogador4': randint(1, 6),
}
ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True)

for c in enumerate(ranking) :
    print(c)
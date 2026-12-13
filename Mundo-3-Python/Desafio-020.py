"""
020
Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios.
Guarde esses resultados em um dicionário e coloque-o em ordem do maior para o menor.
"""
from operator import itemgetter
from random import randint
from time import sleep

jogo = {
    "jogador1": randint(1, 6),
    "jogador2": randint(1, 6),
    "jogador3": randint(1, 6),
    "jogador4": randint(1, 6),
}

print("Valores sorteados:")
for jogador, valor in jogo.items():
    print(f"  {jogador} tirou {valor} no dado.")
    sleep(0.3)

ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True)
print("-=" * 16)
print("  == RANKING DOS JOGADORES ==")
for pos, (jogador, valor) in enumerate(ranking, start=1):
    print(f"  {pos}º lugar: {jogador} com {valor}.")

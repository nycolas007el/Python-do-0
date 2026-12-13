"""
010
Crie um programa que faça o computador jogar Jokenpô (Pedra, Papel e Tesoura) com você.
"""
from random import randint
from time import sleep

itens = ("Pedra", "Papel", "Tesoura")
computador = randint(0, 2)

print("[ 0 ] PEDRA\n[ 1 ] PAPEL\n[ 2 ] TESOURA")
jogador = int(input("Qual é a sua jogada? "))

if jogador not in (0, 1, 2):
    print("JOGADA INVÁLIDA!")
else:
    print("JO")
    sleep(0.6)
    print("KEN")
    sleep(0.6)
    print("PÔ!!!")
    sleep(0.4)
    print("-=" * 13)
    print(f"Computador jogou {itens[computador]}")
    print(f"Jogador jogou {itens[jogador]}")
    print("-=" * 13)

    if computador == jogador:
        print("EMPATE!")
    elif (jogador == 0 and computador == 2) or (jogador == 1 and computador == 0) or (jogador == 2 and computador == 1):
        print("JOGADOR VENCE!")
    else:
        print("COMPUTADOR VENCE!")

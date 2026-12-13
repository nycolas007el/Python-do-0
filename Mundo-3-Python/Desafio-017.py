"""
017
Faça um programa que ajude um jogador da MEGA SENA a criar palpites.
Pergunte quantos jogos serão gerados e sorteie 6 números entre 1 e 60 para cada jogo,
sem repetir números dentro do mesmo jogo.
"""
from random import randint
from time import sleep

jogos = []
palpite = []
quantidade = int(input("Quantos jogos você quer que eu sorteie? "))

for _ in range(0, quantidade):
    while len(palpite) < 6:
        numero = randint(1, 60)
        if numero not in palpite:
            palpite.append(numero)
    palpite.sort()
    jogos.append(palpite[:])
    palpite.clear()

for indice, jogo in enumerate(jogos):
    print(f"Jogo {indice + 1}: {jogo}")
    sleep(0.4)

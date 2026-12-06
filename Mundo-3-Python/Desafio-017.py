"""
017
Faça um programa que ajude um jogador da MEGA SENA a criar palpites!

O programa vai perguntar quantos jogos serão gerados.
Para cada jogo, ele vai sortear 6 números entre 1 e 60 (sem repetir o mesmo número dentro do mesmo jogo!),
colocar em ordem crescente (.sort()) e guardar dentro de uma lista composta jogos = [...].
No final, mostre todos os jogos sorteados linha por linha (com um sleep(0.5) ou sleep(1) se quiser
daremoção!).
"""
import random
from time import sleep

jogos = []
a = []
quant = int(input("Quantos jogos você quer que eu sorteie? "))

for j in range(0, quant):
    t = 0
    while t < 6:
        n = random.randint(1, 60)
        if n not in a:
            a.append(n)
            t += 1
    a.sort()
    jogos.append(a[:])      
    a.clear()            

for i, jogo in enumerate(jogos):
    print(f"Jogo {i + 1}: {jogo}")
    sleep(0.5)
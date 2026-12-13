"""
028
Escreva um programa que faça o computador "pensar" em um número inteiro
entre 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
O programa deverá escrever na tela se o usuário venceu ou perdeu.
"""
import random

computador = random.randint(0, 5)
jogador = int(input("Em que número entre 0 e 5 eu pensei? "))
if jogador == computador:
    print(f"PARABÉNS! Você acertou, eu pensei no número {computador}!")
else:
    print(f"GANHEI! Eu pensei no número {computador} e não no {jogador}!")

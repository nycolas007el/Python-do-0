"""
023
Melhore o jogo do Desafio 028 (do Mundo 1) onde o computador vai "pensar" em um número entre 0 e 10.
Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites
foram necessários para vencer.
"""
from random import randint

computador = randint(0, 10)
print("Sou seu computador... Acabei de pensar em um número entre 0 e 10.")
acertou = False
palpites = 0

while not acertou:
    jogador = int(input("Qual é seu palpite? "))
    palpites += 1
    if jogador == computador:
        acertou = True
    elif jogador < computador:
        print("Mais... Tente novamente.")
    else:
        print("Menos... Tente novamente.")

print(f"Acertou com {palpites} tentativas! Parabéns!")

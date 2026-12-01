'023'
'Melhore o jogo do Desafio 028 (do Mundo 1) onde o computador vai "pensar" em um número entre 0 e 10.'
'Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites'
'foram necessários para vencer!'

import random
n = random.randint(1,5)
n1 = ''
qtd = 0
while n1 != n :  
    n1 = int(input("Digite um número entre 1 e 5 : "))
    if n1 != n :
        print("Você erro o número")
        qtd += 1

print(f"Parabens você errou apenas : {qtd} vezes")
'003'
'Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla.'
'Depois disso, mostre:'

'A listagem de números gerados.'
'Qual é o menor valor que está na tupla.'
'Qual é o maior valor que está na tupla.'

import random

n = random.randint(1,10),random.randint(1,10),random.randint(1,10),random.randint(1,10),random.randint(1,10)
q1= min(n)
q2= max(n)
for c in range(0,5,1):
    print(f"{n[c]}")
print(f"Maior número : {q2}\nMenor número : {q1}")



'028'
'Escreva um programa que faça o computador "pensar" em um número inteiro'
'entre 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.'
'O programa deverá escrever na tela se o usuário venceu ou perdeu!'
import random
n1 = int(input("Digite um número entre 1 e 5 : "))
n = random.randint(1,5)
if n1 == n :
 print(f"\nVocê acertou meu número é : {n}")
else:
 print(f"\nVocê errou meu número é : {n}")
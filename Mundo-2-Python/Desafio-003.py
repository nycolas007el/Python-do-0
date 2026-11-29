'003'
'Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:'

'"O PRIMEIRO valor é maior"'
'"O SEGUNDO valor é maior"'
'"Não existe valor maior, os dois são IGUAIS"'

n1 = int(input("Digite um número : "))
n2 = int(input("Digite outro número : "))

if n1 > n2 :
    print(f"O número maior é : {n1}")
elif n2 > n1 :
    print(f"O número maior é : {n2}")
elif n1 == n2 :
    print(f"Os números são iguais")
else :
    print("Ocorreu algum erro")
'028'
'Crie um programa que leia vários números inteiros pelo teclado.'
'O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada (flag).'
'No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o'
'flag 999!).'
n = 0
soma = 0
qtd = 0
flag = 999
while n != 999 :
    n = int(input("Digite um número : "))
    if n == 999 :
        print()
    else :
        qtd += 1
        soma = soma + n
print(f"Quantidade de números digitados : {qtd}\nO resultado da soma : {soma}")
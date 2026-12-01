'019'
'Crie um programa que leia o ano de nascimento de sete pessoas.'
'No final, mostre quantas pessoas ainda não atingiram a maioridade e'
'quantas já são maiores (considere 18 anos).'


from datetime import date
atual = date.today().year

totm = 0
totM = 0
n = ''
for c in range(0, 7, 1) :
    ano = int(input("Em que ano a pessoa nasceu? "))
    idade = atual - ano
    if idade >= 18:
        totM +=1
    else :  
        totm += 1

print(f"\nQuantidade de pessoas maior que 18 : {totM}\nQuantidade de pessoas menor de 18 : {totm}")
'004'
'Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade:'

'Se ele ainda vai se alistar ao serviço militar (mostrando quantos anos faltam para o alistamento'
'e em qual ano será);'
'Se é a hora exata de se alistar (ao completar 18 anos);'
'Se já passou do tempo do alistamento (mostrando quantos anos já se passaram e em qual ano'
'ele deveria ter se alistado).'

n1 = int(input("Digite a sua idade : "))

if n1 < 18 :
    print(f"Você ainda não pode se alistar\nSeu alistamento será permitido no ano de : {(2026+18)-n1}")
elif n1 == 18 :
    print("Está no ano exato de se alistar")
elif n1 > 18 :
    print(f"Você deveria ter se alitado em : {(2026+18)-n1}")
else :
    print("Ocorreu algum erro")
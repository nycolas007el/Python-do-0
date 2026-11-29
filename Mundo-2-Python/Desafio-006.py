'006'
'A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um'
'atleta e mostre sua categoria, de acordo com a idade:'

'Até 9 anos: MIRIM'
'Até 14 anos: INFANTIL'
'Até 19 anos: JÚNIOR'
'Até 25 anos: SÊNIOR'
'Acima de 25 anos: MASTER'

n1 = int(input("Digite sua idade : "))
if n1 <= 9 :
    print(f"Você esta na categoria mirim com : {n1} anos")
elif n1 > 9 and n1 <=14 :
    print(f"Você esta na categoria infantil com : {n1} anos")
elif n1 > 14 and n1 <=19 :
    print(f"Você esta na categoria júnior com : {n1} anos")
elif n1 > 19 and n1 <=25 :
    print(f"Você esta na categoria sênior com : {n1} anos")
else :
    print(f"Você esta na categoria master com : {n1} anos")
'005'
'Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no'
'final, de acordo com a média atingida:'

'Média abaixo de 5.0: REPROVADO'
'Média entre 5.0 e 6.9: RECUPERAÇÃO'
'Média 7.0 ou superior: APROVADO'

n1 = float(input("Digite sua primeira nota : "))
n2 = float(input("Digite sua segunda nota : "))
m = (n1+n2)/2
if m<=5 :
    print(f"Você foi reprovado com : {m}")
elif m > 5 and m<7 :
    print(f"Você ficou de recuperação com : {m}")
elif m >= 7 and m<=10:
    print(f"Você foi aprovado com : {m}")
else :
    print("Ocorreu algum erro")
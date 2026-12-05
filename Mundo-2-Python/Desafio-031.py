'031'
'Crie um programa que leia a idade e o sexo de várias pessoas.'
'A cada pessoa cadastrada, o programa deverá perguntar se o usuário quer ou não continuar ([S/N]).'
'No final, mostre:'

'Quantas pessoas têm mais de 18 anos.'
'Quantos homens foram cadastrados.'
'Quantas mulheres têm menos de 20 anos.'

q1 = 0
q2 = 0
q3 = 0
c =''
while c.upper() != 'N' :
    n = int(input("Digite uma idade : "))
    m = str(input("Digite o sexo (M/F) : ")).upper()
    if n >= 18 : 
        q1+=1
    if m == 'M' : 
        q2+=1
    if m == 'F' and n < 20:
        q3+=1
    else : 
        print()
    c = str(input("Deseja continuar (S/N)? : "))
print(f"\nQuantidade de pessoas com mais de 18 anos : {q1}\nQuantidade de homens : {q2}\nQuantidades de mulheres com menos de 20 anos : {q3}")

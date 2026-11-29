'034'
'Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento:'

'Para salários superiores a R$ 1.250,00, calcule um aumento de 10%.'
'Para salários inferiores ou iguais a R$ 1.250,00, o aumento é de 15%.'

n1 = float(input("Digite seu salário : "))
if n1 >1250 : 
    print(f"Seu salário com aumento é de : {n1*1.10}")
elif n1 <= 1250 :
    print(f"Seu salário com aumento é de : {n1*1.15}")
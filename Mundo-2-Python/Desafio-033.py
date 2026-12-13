"""
033
Crie um programa que simule o funcionamento de um caixa eletrônico.
Pergunte ao usuário qual será o valor a ser sacado (número inteiro) e informe
quantas cédulas de cada valor serão entregues (R$ 50, R$ 20, R$ 10 e R$ 1).
"""
valor = int(input("Que valor você quer sacar? R$ "))
total = valor
ced = 50
tot_ced = 0

while True:
    if total >= ced:
        total -= ced
        tot_ced += 1
    else:
        if tot_ced > 0:
            print(f"Total de {tot_ced} cédulas de R$ {ced}")
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        tot_ced = 0
        if total == 0:
            break

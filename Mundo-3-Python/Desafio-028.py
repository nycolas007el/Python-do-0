"""
028
Faça um programa que tenha uma função chamada maior(), que receba vários parâmetros com valores
inteiros e informe qual deles é o maior.
"""


def maior(*num):
    print("-" * 35)
    if not num:
        print("Não há nenhum número informado (maior = 0).")
    else:
        print(f"Foram informados {len(num)} valores: {num}")
        print(f"O maior número é: {max(num)}")
    print("-" * 35)


maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()

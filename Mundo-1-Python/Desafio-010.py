"""
010
Crie um programa que leia quanto dinheiro em reais (R$) uma pessoa tem na carteira
e mostre quantos dólares (US$) ela pode comprar.
"""
reais = float(input("Quanto dinheiro você tem na carteira? R$ "))
dolares = reais / 5.00
print(f"Com R$ {reais:.2f} você pode comprar US$ {dolares:.2f}.")

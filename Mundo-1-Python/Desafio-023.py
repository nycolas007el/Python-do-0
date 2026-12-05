"""
023
Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados.
"""
n1 = int(input("Digite um numero milenar : "))
print(f"Seu número é : {n1} \nUnidade : {n1 // 1 % 10}\nDezena : {n1 // 10 % 10}\nCentena: {n1 // 100 % 10}\nMilhar : {n1 // 1000 % 10}")
"""
028
Crie um programa que leia vários números inteiros pelo teclado.
O programa só vai parar quando o usuário digitar o valor 999 (flag).
No final, mostre quantos números foram digitados e a soma entre eles.
"""
soma = 0
qtd = 0

while True:
    numero = int(input("Digite um número (999 para parar): "))
    if numero == 999:
        break
    qtd += 1
    soma += numero

print(f"A soma dos {qtd} valores digitados foi {soma}.")

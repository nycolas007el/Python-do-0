'17'
'Faça um programa que leia um número inteiro e diga se ele é ou não um NÚMERO PRIMO.'

'💡 Como resolver com o laço for:'

'Crie uma variável para contar quantas vezes ele foi dividido: tot = 0'
'Faça um laço de 1 até o próprio número: for c in range(1, num + 1):'
'Se o número for divisível por c (if num % c == 0:), adicione 1 ao contador: tot += 1'
'Fora do laço, se tot == 2: É PRIMO! Senão: NÃO É PRIMO!'

n1 = int(input("Digite um número : "))
tot = 0
for c in range(1, n1 + 1):
    if n1 % c == 0:
        tot += 1
if tot == 2:
    print("Seu número É PRIMO!")
else:
    print("Seu número NÃO É PRIMO!")
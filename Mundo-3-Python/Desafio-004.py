'004'
'Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:'

'Quantas vezes apareceu o valor 9 (num.count(9)).'
'Em que posição foi digitado o primeiro valor 3 (se o 3 tiver sido digitado: if 3 in num: ... '
'else: print("Não foi digitado")).'
'Quais foram os números pares (percorrendo a tupla com for n in num:).'

c = int(input("Digite um número : ")),int(input("Digite um número : ")),int(input("Digite um número : ")),int(input("Digite um número : "))


print(f"Quantidade de vezes que o número 9 foi digitadas : {c.count(9)}")
p = 0
if 3 in c : 
    print(f"O número 3 aparece na posição {c.index(3)+1}")
else :
    print("O número 3 não foi digitado")
for n in c :
    if n % 2 == 0:
        print(f"O número {n} na posição {p + 1} é par")
    p += 1
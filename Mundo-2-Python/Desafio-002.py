'002'
'Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a'
'base de conversão:'

'Digite 1 para BINÁRIO'
'Digite 2 para OCTAL'
'Digite 3 para HEXADECIMAL'

'Use if, elif e else para tratar a escolha do usuário (e avise se ele digitar uma opção inválida!).'

n1 = int(input("Digite um número : "))
print("Digite [1] para BINÁRIO\nDigite [2] para OCTAL\nDigite [3] para HEXADECIMAL")
n2 = int(input("Digite qual a opção da sua escolha : "))

if n2 == 1 :
    print(f"Seu número em binário é : {bin(n1)[2:]}")
elif n2 == 2 : 
    print(f"Seu número em octal é : {oct(n1)[2:]}")
elif n2 == 3 :
    print(f"Seu número em hexadecimal é : {hex(n1)[2:]}")
else :
    print("Ocorreu algum erro")

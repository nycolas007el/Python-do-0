"""
001
Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até
vinte.
Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.
"""
n =True
z = ["Zero","Um","Dois","Três","Quatro","Cinco","Seis","Sete","Oito","Nove","Dez","Onze","Doze","Treze","catorze","Quinze","Dezesseis","Dezessete","Dezoito","Dezenove","Vinte"]
while n == True :
    m = int(input("Digite um número entre 0 e 20 : "))
    if m > 20 or m < 0:
        print("Número inválido")
    else : 
        print(f"Você digitou o número : {z[m]}")
        break
'009'
'Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu'
'preço normal e condição de pagamento:'

'[ 1 ] à vista dinheiro/Pix: 10% de desconto'
'[ 2 ] à vista no cartão: 5% de desconto'
'[ 3 ] em até 2x no cartão: preço formal'
'[ 4 ] 3x ou mais no cartão: 20% de juros'

'Se for na opção 4, pergunte também em quantas parcelas o cliente quer pagar e'
'mostre o valor de cada parcela com juros!'

n1 = float(input("Digite o preço do produto : "))
print("\n'[ 1 ] à vista dinheiro/Pix: 10% de desconto'\n'[ 2 ] à vista no cartão: 5% de desconto'\n'[ 3 ] em até 2x no cartão: preço formal'\n'[ 4 ] 3x ou mais no cartão: 20% de juros'")
n2 = int(input("Digite qual a forma de pagamento : "))
if n2 == 4 :
    n3 = int(input("Deseja dividir em quantas vezes? : "))
else : 
    print("")

if n2 == 1 :
    print(f"O valor a ser pago é : {n1*0.90}")
elif n2 == 2 :
    print(f"O valor a ser pago é : {n1*0.95}")
elif n2 == 3 :
    print(f"O valor a ser pago é : {n1}")
elif n2 == 4 and n3 >=3:
    print(f"O valor total a ser pago é : {n1*1.20}")
elif n2 == 4 and n3<3 :
    print(f"O valor total a ser pago é : {n1}")
else :
    print("Ocorreu algum erro")
'001'
'Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa:'

'O programa deve perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar.'
'Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário do'
'comprador (senão o empréstimo será negado).'
'Mostre na tela se o empréstimo foi CONCEDIDO ou NEGADO, exibindo o valor da prestação e o'
'limite de 30% do salário!'
n1 = float(input("Digite o valor da casa : "))
n2 = float(input("Digite seu salário : "))
n3 = float(input("Digite por quantos anos você vai pagar : "))
if (n1/n3)/12 < n2*0.30 :
    print(f"Seu empréstimo foi concedido\nO valor da prestação é de : {(n1/n3)/12}\nSeu limite de parcela de empréstimo é de : {n2*0.30}")
elif (n1/n3)/12 > n2*0.30 :
    print(f"Seu empréstimo foi negado\nO valor da prestação é de : {(n1/n3)/12}\nSeu limite de parcela de empréstimo é de : {n2*0.30}")
else : 
    print("Ocorreu algum erro")
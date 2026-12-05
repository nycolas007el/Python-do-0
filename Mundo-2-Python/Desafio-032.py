'032'
'Crie um programa que leia o nome e o preço de vários produtos.'
'O programa deverá perguntar se o usuário vai continuar ([S/N]). No final, mostre:'

'Qual é o total gasto na compra.'
'Quantos produtos custam mais de R$ 1.000,00.'
'Qual é o nome do produto mais barato.'
n = ''

v = 1
q1 = 0
q2 = 0
q3 = '',0
while v > 0 :
    n = str(input("Digite o nome do produto : ")) , float(input("Digite o preço do produto : "))
    if v == 1 :
        q3 = n
    q1 +=n[1]
    if n[1] > 1000 :
        q2+=1
    if n[1] < q3[1] :
        q3 = n

    d = str(input("Deseja continuar (S/N)? ")).upper()
    if(d == 'N') :
        v = -1
    else : 
        print()
    v+=1
print(f"Total gasto : {q1}\nQuantidade de produtos mais caro que R$ 1.000,00 : {q2}\nO produto mais barato : {q3[0]}")
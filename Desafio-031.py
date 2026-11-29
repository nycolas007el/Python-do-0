'031'
'Desenvolva um programa que pergunte a distância de uma viagem em Km.'
'Calcule o preço da passagem, cobrando:'

'R$ 0,50 por Km para viagens de até 200 Km.'
'R$ 0,45 por Km para viagens mais longas (acima de 200 Km).'
n1 = float(input("Digite a distancia da viagem em km : "))
if n1 <=200:
    print(f"O custo da viagem é de : {n1 * 0.50}")
else :
    print(f"O custo da viagem é de : {n1 * 0.45}")
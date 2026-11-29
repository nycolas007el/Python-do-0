'029'
'Escreva um programa que leia a velocidade de um carro.'
'Se ele ultrapassar 80 Km/h, mostre uma mensagem dizendo que ele foi multado.'
'A multa vai custar R$ 7,00 por cada Km acima do limite.'
'Mostre uma mensagem de "Tenha um bom dia! Dirija com segurança!" no final de qualquer forma.'
vc = float(input("Digite a velocidade do seu carro : "))
if vc >= 80 : 
    print(f"Você foi multado em R${(vc-80)*7}")
    print("Tenha um bom dia! Dirija com segurança!")
else:
    print("Você não foi multado")
    print("Tenha um bom dia! Dirija com segurança!")
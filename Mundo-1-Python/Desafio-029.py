"""
029
Escreva um programa que leia a velocidade de um carro.
Se ele ultrapassar 80 Km/h, mostre uma mensagem dizendo que ele foi multado.
A multa vai custar R$ 7,00 por cada Km acima do limite.
Mostre uma mensagem de "Tenha um bom dia! Dirija com segurança!" no final de qualquer forma.
"""
velocidade = float(input("Qual é a velocidade atual do carro (Km/h)? "))
if velocidade > 80:
    multa = (velocidade - 80) * 7
    print(f"MULTADO! Você excedeu o limite permitido e deve pagar R$ {multa:.2f}.")
print("Tenha um bom dia! Dirija com segurança!")

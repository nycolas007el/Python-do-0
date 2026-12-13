"""
008
Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e
mostre seu status, de acordo com a tabela oficial.
"""
peso = float(input("Qual é seu peso (Kg)? "))
altura_cm = float(input("Qual é sua altura (em cm)? "))
imc = peso / ((altura_cm / 100) ** 2)

print(f"O IMC dessa pessoa é de {imc:.2f}.")
if imc < 18.5:
    print("Você está ABAIXO DO PESO normal.")
elif imc < 25:
    print("PARABÉNS! Você está na faixa de PESO IDEAL.")
elif imc < 30:
    print("Você está em SOBREPESO.")
elif imc < 40:
    print("Você está em OBESIDADE.")
else:
    print("Você está em OBESIDADE MÓRBIDA, cuidado!")

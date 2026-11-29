'008'
'Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e'
'mostre seu status, de acordo com a tabela abaixo:'

'Abaixo de 18.5: Abaixo do Peso'
'Entre 18.5 e 25: Peso Ideal'
'Entre 25 até 30: Sobrepeso'
'Entre 30 até 40: Obesidade'
'Acima de 40: Obesidade Mórbida'

n1 = float(input("Digite seu peso : "))
n2 = float(input("Digite sua altura (em cm) : "))
imc = n1 /((n2/100)**2)
if imc <= 18.5 :
    print(f"Você está abaixo do peso com : {imc} de imc")
elif imc >18.5 and imc<=25 :
    print(f"Você está no seu peso ideal com : {imc} de imc")
elif imc >25 and imc <=30 :
    print(f"Você está sobrepeso com : {imc} de imc")
elif imc >30 and imc <=40 :
    print(f"Você está com obesidade com : {imc} de imc")
else :
    print(f"Você está com obesidade morbida com : {imc} de imc")
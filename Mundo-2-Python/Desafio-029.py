"""
029
Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor
digitado pelo usuário. O programa será interrompido quando o número for negativo.
"""
while True:
    numero = int(input("Quer ver a tabuada de qual valor? "))
    if numero < 0:
        break
    print("-" * 20)
    for cont in range(1, 11):
        print(f"{numero} x {cont:2} = {numero * cont}")
    print("-" * 20)

print("PROGRAMA TABUADA ENCERRADO. Volte sempre!")

"""
008
Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista.
Caso o número já exista lá dentro, ele não será adicionado. No final, exiba os valores únicos
em ordem crescente.
"""
valores = []
while True:
    numero = int(input("Digite um número: "))
    if numero not in valores:
        valores.append(numero)
        print("Valor adicionado com sucesso!")
    else:
        print("Valor duplicado! Não vou adicionar.")

    resp = input("Deseja continuar? [S/N] ").strip().upper()
    if resp == "N":
        break

valores.sort()
print(f"Você digitou os valores únicos em ordem crescente: {valores}")

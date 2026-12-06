"""
008
Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista.

Regra de ouro: Caso o número já exista lá dentro, ele NÃO será adicionado (avise "Valor duplicado! 
Não vou adicionar...").
A cada número, pergunte se o usuário quer continuar ([S/N]).
No final, exiba todos os valores únicos digitados, em ordem crescente (.sort()).
"""
a = []
while True :
    n = int(input("Digite um número : "))
    if n not in a :
        a.append(n)
        print("Valor foi adicionado")
    else : 
        print("Valor já existe na lista")

    m = str(input("Deseja continuar? (S/N): "))
    if m.upper() == 'N' :
        break
a.sort()
print(f"Todos os valor digitados em ordem crescente : {a}")
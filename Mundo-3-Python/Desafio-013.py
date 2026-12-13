"""
013
Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista composta.
No final, mostre: quantas pessoas foram cadastradas, as mais pesadas e as mais leves.
"""
pessoas = []
dados = []
maior_peso = 0
menor_peso = 0

while True:
    dados.append(input("Nome: ").strip())
    dados.append(float(input("Peso (Kg): ")))

    if len(pessoas) == 0:
        maior_peso = menor_peso = dados[1]
    else:
        if dados[1] > maior_peso:
            maior_peso = dados[1]
        if dados[1] < menor_peso:
            menor_peso = dados[1]

    pessoas.append(dados[:])
    dados.clear()

    resp = input("Deseja continuar? [S/N] ").strip().upper()
    if resp == "N":
        break

print(f"\nAo todo você cadastrou {len(pessoas)} pessoas.")
print(f"O maior peso foi de {maior_peso:.1f}Kg. Peso de: ", end="")
for pessoa in pessoas:
    if pessoa[1] == maior_peso:
        print(f"[{pessoa[0]}] ", end="")

print(f"\nO menor peso foi de {menor_peso:.1f}Kg. Peso de: ", end="")
for pessoa in pessoas:
    if pessoa[1] == menor_peso:
        print(f"[{pessoa[0]}] ", end="")
print()

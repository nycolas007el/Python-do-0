"""
009
Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista,
já na posição correta de inserção (sem usar sort()). No final, mostre a lista ordenada.
"""
valores = []
for cont in range(0, 5):
    numero = int(input("Digite um número: "))
    if cont == 0 or numero > valores[-1]:
        valores.append(numero)
        print("Adicionado ao final da lista...")
    else:
        pos = 0
        while pos < len(valores):
            if numero <= valores[pos]:
                valores.insert(pos, numero)
                print(f"Adicionado na posição {pos} da lista...")
                break
            pos += 1

print(f"Os valores digitados em ordem foram: {valores}")

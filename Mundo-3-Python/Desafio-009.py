"""
009
Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista,
já na posição correta de inserção (sem usar o sort()!).
No final, mostre a lista ordenada na tela.
"""
a = []
for p in range(0, 5):
    n = int(input("Digite um número: "))

    if p == 0 or n > a[-1]:
        a.append(n)
        print("Adicionado ao final da lista...")
    else:

        pos = 0
        while pos < len(a):
            if n <= a[pos]:
                a.insert(pos, n)
                print(f"Adicionado na posição {pos} da lista...")
                break
            pos += 1

print(f"Os valores digitados em ordem foram: {a}")

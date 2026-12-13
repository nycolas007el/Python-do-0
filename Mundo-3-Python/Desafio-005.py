"""
005
Crie um programa que tenha uma única tupla contendo nomes de produtos e seus respectivos preços,
na sequência. No final, mostre uma listagem de preços organizada em forma tabular.
"""
listagem = (
    "Lápis", 1.75,
    "Borracha", 2.00,
    "Caderno", 15.90,
    "Estojo", 25.00,
    "Mochila", 120.32,
    "Livro", 34.90,
)

print("-" * 40)
print(f"{'LISTAGEM DE PREÇOS':^40}")
print("-" * 40)
for pos in range(0, len(listagem), 2):
    print(f"{listagem[pos]:.<30}R${listagem[pos + 1]:>7.2f}")
print("-" * 40)

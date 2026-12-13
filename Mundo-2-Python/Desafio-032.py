"""
032
Crie um programa que leia o nome e o preço de vários produtos.
O programa deverá perguntar se o usuário vai continuar ([S/N]). No final, mostre:
- Qual é o total gasto na compra.
- Quantos produtos custam mais de R$ 1.000,00.
- Qual é o nome do produto mais barato.
"""
total_gasto = 0
acima_1000 = 0
menor_preco = 0
produto_barato = ""
cont = 0

while True:
    produto = input("Nome do produto: ").strip()
    preco = float(input("Preço: R$ "))
    cont += 1
    total_gasto += preco

    if preco > 1000:
        acima_1000 += 1
    if cont == 1 or preco < menor_preco:
        menor_preco = preco
        produto_barato = produto

    resp = " "
    while resp not in ("S", "N"):
        resp = input("Quer continuar? [S/N] ").strip().upper()[0]
    if resp == "N":
        break

print(f"\nO total da compra foi R$ {total_gasto:.2f}.")
print(f"Temos {acima_1000} produtos custando mais de R$ 1.000,00.")
print(f"O produto mais barato foi {produto_barato} que custa R$ {menor_preco:.2f}.")

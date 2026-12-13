"""
012
Faça um algoritmo que leia o preço de um produto e mostre o seu novo preço, com 5% de desconto.
"""
preco = float(input("Qual é o preço do produto? R$ "))
novo_preco = preco * 0.95
print(f"O produto que custava R$ {preco:.2f}, com 5% de desconto, vai custar R$ {novo_preco:.2f}.")

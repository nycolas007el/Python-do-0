"""
031
Desenvolva um programa que pergunte a distância de uma viagem em Km.
Calcule o preço da passagem, cobrando:
- R$ 0,50 por Km para viagens de até 200 Km.
- R$ 0,45 por Km para viagens mais longas (acima de 200 Km).
"""
distancia = float(input("Qual é a distância da sua viagem (em Km)? "))
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45
print(f"O preço da sua passagem será de R$ {preco:.2f}.")

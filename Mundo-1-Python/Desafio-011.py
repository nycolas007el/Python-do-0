"""
011
Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área
e a quantidade de tinta necessária para pintá-la (sabendo que cada litro pinta 2m²).
"""
largura = float(input("Largura da parede (em metros): "))
altura = float(input("Altura da parede (em metros): "))
area = largura * altura
tinta = area / 2
print(f"Sua parede tem a dimensão de {largura:.2f}x{altura:.2f} e sua área é de {area:.2f}m².")
print(f"Para pintar essa parede, você precisará de {tinta:.2f}L de tinta.")

"""
014
Escreva um programa que converta uma temperatura digitada em graus Celsius (°C)
para graus Fahrenheit (°F).
"""
celsius = float(input("Informe a temperatura em °C: "))
fahrenheit = ((celsius * 9) / 5) + 32
print(f"A temperatura de {celsius:.1f}°C corresponde a {fahrenheit:.2f}°F.")

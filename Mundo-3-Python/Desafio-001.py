"""
001
Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até
vinte. Leia um número pelo teclado (entre 0 e 20) e mostre-o por extenso.
"""
contagem = (
    "Zero", "Um", "Dois", "Três", "Quatro", "Cinco",
    "Seis", "Sete", "Oito", "Nove", "Dez", "Onze",
    "Doze", "Treze", "Quatorze", "Quinze", "Dezesseis",
    "Dezessete", "Dezoito", "Dezenove", "Vinte",
)

while True:
    numero = int(input("Digite um número entre 0 e 20: "))
    if 0 <= numero <= 20:
        break
    print("Número inválido. Tente novamente! ", end="")

print(f"Você digitou o número {contagem[numero]}.")

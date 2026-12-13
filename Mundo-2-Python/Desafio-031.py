"""
031
Crie um programa que leia a idade e o sexo de várias pessoas.
A cada pessoa cadastrada, pergunte se o usuário quer continuar ([S/N]). No final, mostre:
- Quantas pessoas têm 18 anos ou mais.
- Quantos homens foram cadastrados.
- Quantas mulheres têm menos de 20 anos.
"""
maiores_18 = 0
total_homens = 0
mulheres_menos_20 = 0

while True:
    idade = int(input("Idade: "))
    sexo = " "
    while sexo not in ("M", "F"):
        sexo = input("Sexo [M/F]: ").strip().upper()[0]

    if idade >= 18:
        maiores_18 += 1
    if sexo == "M":
        total_homens += 1
    if sexo == "F" and idade < 20:
        mulheres_menos_20 += 1

    resp = " "
    while resp not in ("S", "N"):
        resp = input("Quer continuar? [S/N] ").strip().upper()[0]
    if resp == "N":
        break

print(f"\nTotal de pessoas com 18 anos ou mais: {maiores_18}")
print(f"Ao todo temos {total_homens} homens cadastrados.")
print(f"E temos {mulheres_menos_20} mulheres com menos de 20 anos.")

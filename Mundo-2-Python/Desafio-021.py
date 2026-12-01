"021"

"Desenvolva um programa que leia o nome, idade e sexo (M/F) de 4 pessoas. No final do programa, mostre:"

"A média de idade do grupo."
"Qual é o nome do homem mais velho."
"Quantas mulheres têm menos de 20 anos."

n = ""
i = 0
s = ""
mI = 0
hM = ""
ihM = 0
qtdm = 0

for c in range(0, 4, 1):
    n = str(input("Digite um nome : "))
    i = int(input("Digite uma idade : "))
    s = str(input("Digite seu sexo (M/F) : ")).upper()
    mI += i
    if c == 0 and s == "M":
        hM = n
        ihM = i
    else:
        if i > ihM and s == "M":
            hM = n
            ihM = i
        if i >= 20 and s == "F":
            qtdm += 1
print(
    f"\nMédia de idade geral : {mI/4}\nO homem mais velho é : {hM}\nQuantidade de mulheres com mais de 20 anos : {qtdm}"
)

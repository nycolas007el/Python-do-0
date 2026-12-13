"""
021
Desenvolva um programa que leia o nome, idade e sexo (M/F) de 4 pessoas. No final do programa, mostre:
- A média de idade do grupo.
- Qual é o nome do homem mais velho.
- Quantas mulheres têm menos de 20 anos.
"""
soma_idade = 0
homem_mais_velho = ""
maior_idade_homem = 0
mulheres_menos_20 = 0

for pessoa in range(1, 5):
    print(f"----- {pessoa}ª PESSOA -----")
    nome = input("Nome: ").strip()
    idade = int(input("Idade: "))
    sexo = input("Sexo [M/F]: ").strip().upper()
    soma_idade += idade
    if sexo == "M" and (maior_idade_homem == 0 or idade > maior_idade_homem):
        maior_idade_homem = idade
        homem_mais_velho = nome
    if sexo == "F" and idade < 20:
        mulheres_menos_20 += 1

media_idade = soma_idade / 4
print(f"\nA média de idade do grupo é de {media_idade:.1f} anos.")
if homem_mais_velho:
    print(f"O homem mais velho tem {maior_idade_homem} anos e se chama {homem_mais_velho}.")
else:
    print("Nenhum homem foi cadastrado.")
print(f"Ao todo são {mulheres_menos_20} mulheres com menos de 20 anos.")

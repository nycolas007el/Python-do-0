"""
023
Crie um programa que leia nome, sexo (M/F) e idade de várias pessoas, guardando cada pessoa em um
dicionário e todos os dicionários em uma lista. Mostre o total de cadastros, a média de idade,
as mulheres cadastradas e as pessoas com idade acima da média.
"""
galera = []
pessoa = {}
soma_idades = 0

while True:
    pessoa.clear()
    pessoa["nome"] = input("Nome: ").strip()
    while True:
        pessoa["sexo"] = input("Sexo [M/F]: ").strip().upper()
        if pessoa["sexo"] in ("M", "F"):
            break
        print("ERRO! Por favor, digite apenas M ou F.")
    pessoa["idade"] = int(input("Idade: "))
    soma_idades += pessoa["idade"]
    galera.append(pessoa.copy())

    while True:
        resp = input("Deseja continuar? [S/N] ").strip().upper()
        if resp in ("S", "N"):
            break
        print("ERRO! Responda apenas S ou N.")
    if resp == "N":
        break

media = soma_idades / len(galera)
print("-=" * 20)
print(f"Ao todo temos {len(galera)} pessoas cadastradas.")
print(f"A média de idade é de {media:.2f} anos.")

print("As mulheres cadastradas foram: ", end="")
for p in galera:
    if p["sexo"] == "F":
        print(f"{p['nome']} ", end="")

print("\nLista das pessoas que estão acima da média:")
for p in galera:
    if p["idade"] > media:
        print(f"   nome = {p['nome']}; sexo = {p['sexo']}; idade = {p['idade']}")
print("-=" * 20)

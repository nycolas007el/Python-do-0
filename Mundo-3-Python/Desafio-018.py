"""
018
Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta.
Mostre um boletim com a média de cada aluno e permita consultar as notas individuais (999 interrompe).
"""
ficha = []

while True:
    nome = input("Nome: ").strip()
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    media = (nota1 + nota2) / 2
    ficha.append([nome, [nota1, nota2], media])
    resp = input("Quer continuar? [S/N] ").strip().upper()
    if resp == "N":
        break

print("-" * 26)
print(f"{'No.':<4}{'NOME':<10}{'MÉDIA':>8}")
print("-" * 26)
for i, aluno in enumerate(ficha):
    print(f"{i:<4}{aluno[0]:<10}{aluno[2]:>8.1f}")

while True:
    print("-" * 35)
    opc = int(input("Mostrar notas de qual aluno? (999 interrompe): "))
    if opc == 999:
        print("FINALIZANDO...")
        break
    if 0 <= opc < len(ficha):
        print(f"Notas de {ficha[opc][0]} são {ficha[opc][1]}")
    else:
        print("Aluno não encontrado! Tente novamente.")

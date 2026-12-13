"""
019
Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário.
No final, mostre o conteúdo da estrutura na tela.
"""
aluno = {}
aluno["nome"] = input("Nome do aluno: ").strip()
aluno["media"] = float(input(f"Média de {aluno['nome']}: "))

if aluno["media"] >= 7:
    aluno["situacao"] = "Aprovado"
elif 5 <= aluno["media"] < 7:
    aluno["situacao"] = "Recuperação"
else:
    aluno["situacao"] = "Reprovado"

print("-" * 25)
for chave, valor in aluno.items():
    print(f"- {chave} é igual a {valor}")

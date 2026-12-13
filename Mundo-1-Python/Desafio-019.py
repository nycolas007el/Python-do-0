"""
019
Um professor quer sortear um dos seus quatro alunos para apagar o quadro.
Faça um programa que ajude ele, lendo o nome dos quatro alunos e escrevendo na tela o
nome do escolhido.
"""
import random

aluno1 = input("Primeiro aluno: ").strip()
aluno2 = input("Segundo aluno: ").strip()
aluno3 = input("Terceiro aluno: ").strip()
aluno4 = input("Quarto aluno: ").strip()
alunos = [aluno1, aluno2, aluno3, aluno4]
print(f"O aluno escolhido foi {random.choice(alunos)}!")

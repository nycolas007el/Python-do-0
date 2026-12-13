"""
020
O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos.
Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.
"""
import random

aluno1 = input("Primeiro aluno: ").strip()
aluno2 = input("Segundo aluno: ").strip()
aluno3 = input("Terceiro aluno: ").strip()
aluno4 = input("Quarto aluno: ").strip()

lista = [aluno1, aluno2, aluno3, aluno4]
random.shuffle(lista)

print(f"A ordem de apresentação será: {lista}")

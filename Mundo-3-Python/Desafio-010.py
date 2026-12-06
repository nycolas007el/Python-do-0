"""
010
Crie um programa que vai ler vários números e colocar em uma lista (perguntando se quer continuar [S/N]). Depois disso, mostre:

Quantos números foram digitados (len(lista)).
A lista de valores, ordenada de forma decrescente (lista.sort(reverse=True)).
Se o valor 5 foi digitado e está ou não na lista (if 5 in lista:).
"""

a = []
while True :
    n = int(input("Digite um número : "))
    a.append(n)
    m = str(input("Deseja continuar ? (S/N) : "))
    if m.upper() == 'N' :
        break
q1 = len(a)
q2 = a.sort(reverse=True)
q3 = 'O número 5 não está na lista'
if 5 in a :
    q3 = 'O número 5 está na lista'

print(f"Foram digitados : {q1} números\nA lista em ordem decrescente : {a}\n{q3}")
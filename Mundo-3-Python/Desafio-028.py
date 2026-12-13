"""
028
Faça um programa que tenha uma função chamada maior(), que receba vários parâmetros com valores inteiros
(def maior(*num):).
Seu programa tem que analisar todos os valores e dizer qual deles é o maior (sem quebrar mesmo se você 
chamar maior() vazio sem nenhum número!).

Exemplo de chamadas no programa principal:

python
maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()
"""
def maior(*num):
    print("--"*15)
    if not num :
        print("        Não a número") 
    else :
        print(f"     O maior número é : {max(num)}")
    print("--"*15)

maior()
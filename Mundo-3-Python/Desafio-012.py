"""
012
Crie um programa onde o usuário digite uma expressão qualquer que use parênteses (ex: ((a+b)*c) ou ((a+b)).
Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem 
correta!
"""

n = str(input("Digite uma expressão : "))
pilha = []
for s in n : 
    if s == '(' :
        pilha.append('(')
    elif s == ')' :

        if len(pilha) > 0:
            pilha.pop()
        else :
            pilha.append(')')
            break
if len(pilha) == 0 :
    print("Expressão valida")
else :
    print("Expressão não valida")
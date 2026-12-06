"""
011
Crie um programa que vai ler vários números e colocar em uma lista (perguntando se quer continuar [S/N]).
Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares
digitados, respectivamente.Ao final, mostre o conteúdo das três listas geradas!
"""
a = []
b = []
c = []
p = -1
while True :
    n = int(input("Digite um número : "))
    a.append(n)
    p+=1
    m = str(input("Deseja continuar? (S/N) : "))
    if m.upper() == 'N' : 
        break
t = 0
while t <= p :
    if a[t] % 2 == 0 :
        b.append(a[t])  
    else :
        c.append(a[t])
    t+=1
print("Lista 1")
for item in a :
    print(item)
print("Lista 2")
for item in b :
    print(item)
print("Lista 3")
for item in c :
    print(item)
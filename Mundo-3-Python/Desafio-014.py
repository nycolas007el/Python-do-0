"""
014
Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma única lista
que mantenha separados os valores pares e ímpares (ou seja: num = [[], []], onde num[0] são os pares e
num[1] são os ímpares!).
No final, mostre os valores pares e ímpares em ordem crescente!
"""
a = [[],[]]
for c in range(0, 7, 1) :
    n = int(input("Digite um número : "))
    if n % 2 == 0 :
        a[0].append(n)
    else : 
        a[1].append(n)
a[0].sort()
a[1].sort()
print("Lista 1")
for t in a[0] :
    print(t)
print("Lista 2")
for t in a[1] :
    print(t)
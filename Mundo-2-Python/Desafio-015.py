'015'
'Desenvolva um programa que leia seis números inteiros digitados pelo'
'usuário (usando um input() dentro do for).'
'Calcule e mostre a soma apenas daqueles que forem PARES.'
'Se o valor digitado for ímpar, desconsidere-o (não some!).'
m = 0
for c in range(0, 6, 1) :
   n =  int(input("Digite um número : "))
   if n%2 == 0 :
    m += n
print(m)
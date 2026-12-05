"""
033
Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
"""
n1 = int(input("Digite o número 1 : "))
n2 = int(input("Digite o número 2 : "))
n3 = int(input("Digite o número 3 : "))
if n2 > n1 and n2> n3 and n3<n1 :
 print(f"O maior número é : {n2}|\nO menor número é : {n3}")
elif n2 > n1 and n2>n3 and n1<n3 : 
 print(f"O maior número é : {n2}|\nO menor número é : {n1}")
elif n3 > n1 and n3>n2 and n2<n1 :
 print(f"O maior número é : {n3}|\nO menor número é : {n2}")
elif n3 > n1 and n3>n2 and n1<n2 :
 print(f"O maior número é : {n3}|\nO menor número é : {n1}")
elif n1 > n3 and n1>n2 and n2<n3 :
 print(f"O maior número é : {n1}|\nO menor número é : {n2}")
elif n1 > n3 and n1>n2 and n3<n2 :
 print(f"O maior número é : {n1}|\nO menor número é : {n3}")

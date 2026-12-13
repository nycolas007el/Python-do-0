"""
026
Faça um programa que tenha uma função chamada escreva(), que receba um texto qualquer como parâmetro e 
mostre uma mensagem com tamanho adaptável (as linhas em cima e embaixo crescem junto com o tamanho da 
frase!).

Exemplo:

text
~~~~~~~~~~~~~~~
  Olá, Mundo!  
~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~
  Curso de Python no YouTube  
~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""

def escreva(pa) :
    len(pa)
    print("~"*(len(pa)+4))
    print(f"  {pa}")
    print("~"*(len(pa)+4))

n = str(input("Digite uma palavra : "))
escreva(n)
"""
005
Crie um programa que tenha uma única tupla contendo nomes de produtos e seus respectivos preços,
na sequência.
No final, mostre uma listagem de preços, organizando os dados em forma tabular (bem alinhada!).
"""

""" 
listagem = (
    'Lápis', 1.75,
    'Borracha', 2.00,
    'Caderno', 15.90,
    'Estojo', 25.00,
    'Mochila', 120.32,
    'Livro', 34.90
) 
"""

""" 
----------------------------------------
           LISTAGEM DE PREÇOS
----------------------------------------
Lápis.........................R$   1.75
Borracha......................R$   2.00
Caderno.......................R$  15.90
...
---------------------------------------- 
"""

p = 0
q = 1
listagem = (
    'Lápis', 1.75,
    'Borracha', 2.00,
    'Caderno', 15.90,
    'Estojo', 25.00,
    'Mochila', 120.32,
    'Livro', 34.90
) 
print("-----------------------------------------\n"
      "           LISTAGEM DE PREÇOS            \n"
      "-----------------------------------------\n")

for c in range(0,6,1) :
    print(f"{listagem[p]:.<30} {listagem[q]:>7}")
    p+=2
    q+=2
print("\n-----------------------------------------\n")
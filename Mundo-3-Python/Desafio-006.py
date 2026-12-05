"""
006
Crie um programa que tenha uma tupla com várias palavras (não usar acentos).
Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.
"""

pasta = ('Sol', 'lua', 'estrela', 'vento', 
'chuva', 'mar', 'rio', 'montanha', 'arvore', 
'flor', 'caminho', 'casa', 'amigo', 'tempo', 
'musica', 'sonho', 'coragem', 'calma', 'viagem', 
'liberdade')

for p in pasta:
    print(f"\nNa palavra {p.upper()} temos: ", end="")
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=" ")
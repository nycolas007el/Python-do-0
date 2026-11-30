'018'
'Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.'

'💡 Dica de Manipulação de Texto do Mundo 1:'

'Leia a frase, tire os espaços das pontas e jogue para maiúsculas:'
'frase = str(input("...")).strip().upper()'
'Divida as palavras em lista: palavras = frase.split()'
'Junte tudo sem nenhum espaço no meio: junto = ''.join(palavras)'
'Para inverter a palavra:'
'Você pode usar o laço for:'

'inverso = '' '
'for letra in range(len(junto) - 1, -1, -1):'
'    inverso += junto[letra]'
'Ou o fatiamento ninja do Python: inverso = junto[::-1]!'
'Se inverso == junto: Temos um palíndromo!'

frase = str(input("Digite uma frase/palavra : ")).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)

inverso = ''
for letra in range(len(junto)-1,-1,-1) :
    inverso += junto[letra]

if inverso == junto :
    print("Temos um palíndromo")
else :
    print("não temos um palíndromo")
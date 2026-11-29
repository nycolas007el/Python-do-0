'007'
'Refaça o Desafio 035 dos Triângulos, acrescentando o recurso de mostrar que tipo de'
'triângulo será formado:'

'Primeiro verifique se as três retas PODEM formar um triângulo (com a regra do Mundo 1);'
'Se puderem formar, use um if/elif/else aninhado para classificar:'
'EQUILÁTERO: r1 == r2 == r3'
'ESCALENO: r1 != r2 and r2 != r3 and r1 != r3'
'ISÓSCELES: se não for nenhum dos dois acima, só pode ser isósceles!'

n1 = float(input("Digite o valor de uma reta : ")) 
n2 = float(input("Digite o valor de outra reta : "))
n3 = float(input("Digite o valor de mais uma reta : "))
if n1 + n2 > n3 and n3 + n1 > n2 and n3 + n2 > n1:
    print("As retas podem formar um triângulo: ", end="")
    if n1 == n2 == n3:
        print("EQUILÁTERO!")
    elif n1 != n2 and n1 != n3 and n2 != n3:
        print("ESCALENO!")
    else:
        print("ISÓSCELES!")
else:
    print("As retas NÃO PODEM formar um triângulo!")
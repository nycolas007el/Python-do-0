"""
007
Refaça o Desafio 035 dos Triângulos, acrescentando o recurso de mostrar que tipo de
triângulo será formado (EQUILÁTERO, ISÓSCELES ou ESCALENO).
"""
reta1 = float(input("Primeiro segmento: "))
reta2 = float(input("Segundo segmento: "))
reta3 = float(input("Terceiro segmento: "))

if reta1 + reta2 > reta3 and reta1 + reta3 > reta2 and reta2 + reta3 > reta1:
    print("Os segmentos podem formar um triângulo: ", end="")
    if reta1 == reta2 == reta3:
        print("EQUILÁTERO!")
    elif reta1 != reta2 and reta1 != reta3 and reta2 != reta3:
        print("ESCALENO!")
    else:
        print("ISÓSCELES!")
else:
    print("Os segmentos NÃO PODEM formar um triângulo!")

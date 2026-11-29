'010'
'Crie um programa que faça o computador jogar Jokenpô com você:'

'Mostre um menu:'
'[ 0 ] PEDRA'
'[ 1 ] PAPEL'
'[ 2 ] TESOURA'
'O computador sorteia uma jogada usando randint(0, 2);'
'Crie uma lista com os nomes: itens = (Pedra, Papel, Tesoura);'
'Faça uma contagem emocionante com time.sleep:'
from time import sleep
import random
print("\n'[ 0 ] PEDRA'\n'[ 1 ] PAPEL'\n'[ 2 ] TESOURA'\n")
n1 = int(input("Escolha uma da opções acima : "))
n2 = random.randint(0,2)
sleep(1)
print("JO")
sleep(1)
print("KEN")
sleep(1)
print("PÔ!!!")
sleep(1)
if n1 == 0 :
    print("Você jogou Pedra")
elif n1 == 1 :
    print("Você jogou papel")
elif n1 == 2 :
    print("Você jogou tesoura")
else :
    print("")

if n2 == 0 :
    print("Python jogou Pedra")
elif n2 == 1 :
    print("Python jogou papel")
elif n2 == 2 :
    print("Python jogou tesoura")
else :
    print("")

if n1 == 0 and n2 == 0 :
    print("Empate")
elif n1 == 1 and n2 == 1 :
    print("Empate")
elif n1 == 2 and n2 == 2 :
    print("Empate")
elif n1 == 1 and n2 == 0 :
    print("Você ganhou")
elif n1 == 1 and n2 == 2 :
    print("Python ganhou")
elif n1 == 2 and n2 == 0 :
    print("Python ganhou")
elif n1 == 0 and n2 == 1 :
    print("Python ganhou")
elif n1 == 0 and n2 == 2 :
    print("Você ganhou")
elif n1 == 2 and n2 == 1 :
    print("Você ganhou")
else :
    print("Ocorreu algum erro")
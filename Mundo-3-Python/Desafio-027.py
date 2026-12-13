"""
027
Faça um programa que tenha uma função chamada contador(), que receba três parâmetros:
inicio, fim e passo, realizando contagens crescentes, regressivas e personalizadas.
"""
from time import sleep


def contador(inicio, fim, passo):
    if passo < 0:
        passo *= -1
    if passo == 0:
        passo = 1

    print("-=" * 20)
    print(f"Contagem de {inicio} até {fim} de {passo} em {passo}:")
    cont = inicio
    if inicio < fim:
        while cont <= fim:
            print(f"{cont} ", end="", flush=True)
            sleep(0.2)
            cont += passo
    else:
        while cont >= fim:
            print(f"{cont} ", end="", flush=True)
            sleep(0.2)
            cont -= passo
    print("FIM!")


contador(1, 10, 1)
contador(10, 0, 2)

print("-=" * 20)
print("Agora é sua vez de personalizar a contagem!")
ini = int(input("Início: "))
fim = int(input("Fim:    "))
pas = int(input("Passo:  "))
contador(ini, fim, pas)

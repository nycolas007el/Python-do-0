"""
024
Crie um programa que leia dois valores e mostre um menu na tela:
[ 1 ] somar | [ 2 ] multiplicar | [ 3 ] maior | [ 4 ] novos números | [ 5 ] sair
Seu programa deverá realizar a operação solicitada em cada caso até o usuário escolher sair.
"""
num1 = float(input("Primeiro valor: "))
num2 = float(input("Segundo valor: "))
opcao = 0

while opcao != 5:
    print(
        "\n[ 1 ] somar\n"
        "[ 2 ] multiplicar\n"
        "[ 3 ] maior\n"
        "[ 4 ] novos números\n"
        "[ 5 ] sair do programa"
    )
    opcao = int(input(">>>>> Qual é a sua opção? "))

    if opcao == 1:
        print(f"A soma entre {num1} + {num2} é {num1 + num2}.")
    elif opcao == 2:
        print(f"O resultado de {num1} x {num2} é {num1 * num2}.")
    elif opcao == 3:
        if num1 > num2:
            print(f"Entre {num1} e {num2}, o maior valor é {num1}.")
        elif num2 > num1:
            print(f"Entre {num1} e {num2}, o maior valor é {num2}.")
        else:
            print("Os dois valores são iguais!")
    elif opcao == 4:
        print("Informe os números novamente:")
        num1 = float(input("Primeiro valor: "))
        num2 = float(input("Segundo valor: "))
    elif opcao == 5:
        print("Finalizando...")
    else:
        print("Opção inválida. Tente novamente!")
print("Fim do programa! Volte sempre!")

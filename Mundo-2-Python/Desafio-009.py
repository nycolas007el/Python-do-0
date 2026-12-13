"""
009
Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu
preço normal e condição de pagamento:
- [ 1 ] à vista dinheiro/Pix: 10% de desconto
- [ 2 ] à vista no cartão: 5% de desconto
- [ 3 ] em até 2x no cartão: preço formal
- [ 4 ] 3x ou mais no cartão: 20% de juros
"""
preco = float(input("Preço das compras: R$ "))
print(
    "[ 1 ] à vista dinheiro/Pix (10% de desconto)\n"
    "[ 2 ] à vista no cartão (5% de desconto)\n"
    "[ 3 ] 2x no cartão (sem juros)\n"
    "[ 4 ] 3x ou mais no cartão (20% de juros)"
)
opcao = int(input("Qual é a opção? "))

if opcao == 1:
    total = preco * 0.90
elif opcao == 2:
    total = preco * 0.95
elif opcao == 3:
    total = preco
    parcela = total / 2
    print(f"Sua compra será parcelada em 2x de R$ {parcela:.2f} SEM JUROS.")
elif opcao == 4:
    parcelas = int(input("Quantas parcelas? "))
    if parcelas >= 3:
        total = preco * 1.20
        print(f"Sua compra será parcelada em {parcelas}x de R$ {total / parcelas:.2f} COM JUROS.")
    else:
        total = preco
        print(f"Parcelamento de {parcelas}x sem juros: R$ {total / parcelas:.2f} por parcela.")
else:
    total = preco
    print("OPÇÃO INVÁLIDA de pagamento!")

print(f"Sua compra de R$ {preco:.2f} vai custar R$ {total:.2f} no final.")

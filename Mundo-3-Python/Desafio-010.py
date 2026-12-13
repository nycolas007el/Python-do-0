"""
010
Crie um programa que leia vários números e os coloque em uma lista. Depois mostre:
- Quantos números foram digitados.
- A lista de valores ordenada de forma decrescente.
- Se o valor 5 foi digitado e está ou não na lista.
"""
valores = []
while True:
    valores.append(int(input("Digite um número: ")))
    resp = input("Deseja continuar? [S/N] ").strip().upper()
    if resp == "N":
        break

valores.sort(reverse=True)
print(f"\nForam digitados {len(valores)} elementos.")
print(f"Os valores em ordem decrescente são: {valores}")
if 5 in valores:
    print("O valor 5 faz parte da lista!")
else:
    print("O valor 5 não foi encontrado na lista!")

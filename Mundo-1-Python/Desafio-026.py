"026"

"Faça um programa que leia uma frase pelo teclado e mostre:"

'Quantas vezes aparece a letra "A".'
"Em que posição ela aparece a primeira vez."
"Em que posição ela aparece a última vez."

n1 = str(input("Digite uma frase : "))
print(
    f"Quantidade de 'A' na sua frase é : {n1.upper().count('A')},\nA primeira letra 'A' aparece na posição : {n1.upper().find('A')+1}\nA ultima letra 'A' aparece na posição : {n1.upper().rfind('A') + 1}"
)

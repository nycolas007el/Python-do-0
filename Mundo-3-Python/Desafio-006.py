"""
006
Crie um programa que tenha uma tupla com várias palavras (sem acentos).
Depois disso, mostre, para cada palavra, quais são as suas vogais.
"""
palavras = (
    "Sol", "lua", "estrela", "vento",
    "chuva", "mar", "rio", "montanha", "arvore",
    "flor", "caminho", "casa", "amigo", "tempo",
    "musica", "sonho", "coragem", "calma", "viagem",
    "liberdade",
)

for palavra in palavras:
    print(f"\nNa palavra {palavra.upper()} temos: ", end="")
    for letra in palavra:
        if letra.lower() in "aeiou":
            print(letra.lower(), end=" ")
print()

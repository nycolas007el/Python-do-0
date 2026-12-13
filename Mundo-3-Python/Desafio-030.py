"""
030
Crie um programa que tenha uma função chamada voto() que receba como parâmetro o ano de
nascimento de uma pessoa, retornando um texto indicando se o voto é NEGADO, OPCIONAL ou OBRIGATÓRIO.
"""


def voto(ano_nasc):
    from datetime import date

    idade = date.today().year - ano_nasc
    if idade < 16:
        return f"Com {idade} anos: VOTO NEGADO."
    elif 16 <= idade < 18 or idade > 70:
        return f"Com {idade} anos: VOTO OPCIONAL."
    else:
        return f"Com {idade} anos: VOTO OBRIGATÓRIO."


nasc = int(input("Em que ano você nasceu? "))
print(voto(nasc))

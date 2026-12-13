"""
030
Crie um programa que tenha uma função chamada voto() que vai receber como parâmetro o ano de nascimento 
de uma pessoa, retornando (return) um texto indicando se uma pessoa tem voto NEGADO, OPCIONAL ou 
OBRIGATÓRIO nas eleições:

Menos de 16 anos: NEGADO
16 ou 17 anos, ou acima de 70 anos: OPCIONAL
Entre 18 e 70 anos: OBRIGATÓRIO

💡 Dica de Ouro (Escopo de Importação):
Se você colocar from datetime import date dentro da função voto(), ele economiza memória quando não 
precisa!
E lembre: a função voto() não dá print() lá dentro — ela usa return f"Com {idade} anos: VOTO 
OBRIGATÓRIO.", e o programa principal é quem dá print(voto(nasc))!
"""
from datetime import datetime

def voto(dn) :
    if datetime.now().year - dn < 16 :
        return "Negado"
    elif datetime.now().year - dn >= 16 and datetime.now().year - dn < 18 or datetime.now().year - dn >= 70:
        return "Opicional"
    else : 
         return "Obrigatório"

print(voto(1990))
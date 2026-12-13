"""
024
Aprimore o Desafio 022 (dos jogadores de futebol) para que ele funcione com vários jogadores, incluindo 
um sistema de visualização de detalhes do aproveitamento de cada jogador (igual ao boletim do Desafio 018!).

Exemplo de execução:

text
cod nome           gols               total
---------------------------------------------
0   João           [1, 2]             3
1   Pedro          [0, 3, 2]          5
---------------------------------------------
Mostrar dados de qual jogador? (999 para parar) 1
-- LEVANTAMENTO DO JOGADOR Pedro:
   No jogo 1 fez 0 gols.
   No jogo 2 fez 3 gols.
   No jogo 3 fez 2 gols.
Mostrar dados de qual jogador? (999 para parar) 999
<< VOLTE SEMPRE >>
"""
q = []
while True:
    nome = str(input("Digite o nome do jogador: "))
    partidas = int(input(f"Quantas partidas {nome} jogou? "))
    p = []
    for n in range(1, partidas + 1):
        p.append(int(input(f"  Quantos gols na partida {n}? ")))

    d = {}
    d['nome'] = nome
    d['gols'] = p[:]
    d['total'] = sum(p)
    q.append(d.copy())

    resp = str(input("Deseja continuar? [S/N] ")).strip().upper()
    if resp == 'N':
        break

print("-=" * 22)
print(f"{'cod':<4}{'nome':<15}{'gols':<15}{'total':<5}")
print("-" * 44)
for k, v in enumerate(q):
    print(f"{k:<4}{v['nome']:<15}{str(v['gols']):<15}{v['total']:<5}")
print("-" * 44)


while True:
    l = int(input("Mostrar dados de qual jogador? (999 para parar): "))
    if l == 999:
        break
    if 0 <= l < len(q):
        print(f" -- LEVANTAMENTO DO JOGADOR {q[l]['nome']}:")
        for i, g in enumerate(q[l]['gols']):
            print(f"    No jogo {i + 1} fez {g} gols.")
    else:
        print(f"ERRO! Não existe jogador com código {l}!")
    print("-" * 44)
print("<< VOLTE SEMPRE >>")
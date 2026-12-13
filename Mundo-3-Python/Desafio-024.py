"""
024
Aprimore o Desafio 022 para que funcione com vários jogadores, incluindo um sistema de
visualização de detalhes do aproveitamento de cada jogador (999 interrompe).
"""
time = []

while True:
    nome = input("Digite o nome do jogador: ").strip()
    total_partidas = int(input(f"Quantas partidas {nome} jogou? "))
    partidas = []
    for cont in range(1, total_partidas + 1):
        partidas.append(int(input(f"  Quantos gols na partida {cont}? ")))

    jogador = {
        "nome": nome,
        "gols": partidas[:],
        "total": sum(partidas),
    }
    time.append(jogador.copy())

    resp = input("Deseja continuar? [S/N] ").strip().upper()
    if resp == "N":
        break

print("-=" * 22)
print(f"{'cod':<4}{'nome':<15}{'gols':<15}{'total':<5}")
print("-" * 44)
for cod, jog in enumerate(time):
    print(f"{cod:<4}{jog['nome']:<15}{str(jog['gols']):<15}{jog['total']:<5}")
print("-" * 44)

while True:
    busca = int(input("Mostrar dados de qual jogador? (999 para parar): "))
    if busca == 999:
        break
    if 0 <= busca < len(time):
        print(f" -- LEVANTAMENTO DO JOGADOR {time[busca]['nome']}:")
        for i, gols in enumerate(time[busca]["gols"], start=1):
            print(f"    No jogo {i} fez {gols} gols.")
    else:
        print(f"ERRO! Não existe jogador com código {busca}!")
    print("-" * 44)
print("<< VOLTE SEMPRE >>")

"""
022
Crie um programa que gerencie o aproveitamento de um jogador de futebol.
Leia o nome, quantas partidas jogou e os gols em cada partida, guardando tudo em um dicionário.
"""
jogador = {}
partidas = []

jogador["nome"] = input("Nome do jogador: ").strip()
total_partidas = int(input(f"Quantas partidas {jogador['nome']} jogou? "))

for cont in range(1, total_partidas + 1):
    partidas.append(int(input(f"  Quantos gols na partida {cont}? ")))

jogador["gols"] = partidas[:]
jogador["total"] = sum(partidas)

print("-=" * 20)
for chave, valor in jogador.items():
    print(f"{chave}: {valor}")

print("-=" * 20)
print(f"O jogador {jogador['nome']} jogou {len(jogador['gols'])} partidas.")
for i, gols in enumerate(jogador["gols"], start=1):
    print(f"   => Na partida {i}, fez {gols} gols.")
print(f"Foi um total de {jogador['total']} gols.")

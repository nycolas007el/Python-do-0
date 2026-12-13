"""
002
Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro.
Depois mostre:
- Os 5 primeiros colocados.
- Os últimos 4 colocados.
- Os times em ordem alfabética.
- Em que posição na tabela está um time específico.
"""
times = (
    "Flamengo", "Palmeiras", "Cruzeiro", "Fluminense", "Bahia",
    "Athletico-PR", "Santos", "Bragantino", "Vasco da Gama", "Atlético-MG",
    "São Paulo", "Corinthians", "Coritiba", "EC Vitória", "Mirassol",
    "Grêmio", "Botafogo", "Internacional", "Remo", "Chapecoense",
)

print(f"Os 5 primeiros são: {times[0:5]}")
print(f"Os 4 últimos são: {times[-4:]}")
print(f"Times em ordem alfabética: {sorted(times)}")
print(f"O Palmeiras está na {times.index('Palmeiras') + 1}ª posição.")

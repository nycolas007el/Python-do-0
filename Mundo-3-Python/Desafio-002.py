'002'
'Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro '
'(na ordem de colocação). Depois mostre:'

'Apenas os 5 primeiros colocados (times[0:5]).'
'Os últimos 4 colocados (times[-4:]).'
'Uma lista com os times em ordem alfabética (sorted(times)).'
'Em que posição na tabela está um time específico da sua escolha (ex: "Flamengo" ou "Palmeiras",'
'lembrando de somar + 1 no .index(), já que o Python começa no 0!).'

times = "Framengo","Palmeiras","Cruzeiro","Fluminense","Bahia","Athletico-PR","Santos","Bragantino","Vasco da gama","Athético-MG","São Paulo","Corinthians","Coritiba","EC Vitória","Mirassol","Grêmio","Botafogo","Internacional","Remo","Chapecoense"

print(f"Cinco primeiros : {times[0:5]}")
print(f"\nOs ultimos 4 : {times[-4:]}")
print(f"\nOs times em ordem alfabética : {sorted(times)}")
print(f"\nO time {times[0]} está na primeira colocação")

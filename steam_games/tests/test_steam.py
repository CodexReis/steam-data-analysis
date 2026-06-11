import csv
import random

with open("steam_games/data/steam_games.csv", encoding="utf-8") as origem:

    reader = list(csv.reader(origem))

cabecalho = reader[0]
dados = reader[1:]

amostra = random.sample(dados, 20)

with open(
    "steam_games/data/amostra_20.csv",
    "w",
    newline="",
    encoding="utf-8"
) as destino:

    writer = csv.writer(destino)

    writer.writerow(cabecalho)
    writer.writerows(amostra)
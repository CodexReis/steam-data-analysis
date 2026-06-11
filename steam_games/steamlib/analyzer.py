from collections import defaultdict


class SteamAnalyzer:
    """
    Classe responsável pelas análises realizadas
    sobre o conjunto de jogos carregado.

    """
    def __init__(self, games):
        """
        Inicializa o analisador.

        Args:
            games (list): Lista de objetos Game.

        """
        self.games = games

    def percentual_gratuitos_pagos(self):
        """
        Calcula o percentual de jogos gratuitos e pagos.

        Returns:
            dict: Dicionário contendo os percentuais.

        """
        total = len(self.games)

        gratuitos = 0

        for game in self.games:
            if game.is_free:
                gratuitos += 1

        pagos = total - gratuitos

        return {
            "gratuitos": round(gratuitos * 100 / total, 2),
            "pagos": round(pagos * 100 / total, 2)
        }

    def ano_com_mais_jogos(self):
        """
        Determina o ano com maior quantidade de lançamentos.

        Em caso de empate, retorna todos os anos empatados.

        Returns:
            list: Lista com os anos vencedores.

        """     
        anos = defaultdict(int)

        for game in self.games:

            if len(game.release_date) < 4:
                continue

            ano = game.release_date[-4:]

            if ano.isdigit():
                anos[ano] += 1

        maior = max(anos.values())

        return [
            ano
            for ano, qtd in anos.items()
            if qtd == maior
        ]

    def jogo_mais_caro(self):
        """
        Pergunta 3 escolhida:
        Qual é o jogo mais caro da plataforma?

        """
        return max(
            self.games,
            key=lambda game: game.price
        )
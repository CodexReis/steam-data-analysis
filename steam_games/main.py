from steamlib.loader import SteamLoader
from steamlib.analyzer import SteamAnalyzer


def main():    
    """
    Função principal do programa.

    Responsável por:
    1. Carregar os dados.
    2. Executar as análises.
    3. Exibir os resultados das três perguntas.

    """
    loader = SteamLoader(
        "steam_games/data/steam_games.csv"
    )

    games = loader.load_games()

    analyzer = SteamAnalyzer(games)

    print("\nPERGUNTA 1")
    resultado = analyzer.percentual_gratuitos_pagos()

    print(
        f"Jogos gratuitos: {resultado['gratuitos']}%"
    )

    print(
        f"Jogos pagos: {resultado['pagos']}%"
    )

    print("\nPERGUNTA 2")

    anos = analyzer.ano_com_mais_jogos()

    print(
        f"Ano(s) com maior número de lançamentos: {anos}"
    )

    print("\nPERGUNTA 3")

    jogo = analyzer.jogo_mais_caro()

    print(
        f"Jogo mais caro: {jogo.name}"
    )

    print(
        f"Preço: ${jogo.price}"
    )


if __name__ == "__main__":
    main()


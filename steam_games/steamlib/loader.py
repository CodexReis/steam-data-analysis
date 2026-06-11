import csv

from steamlib.game import Game
from steamlib.exceptions import SteamFileError



class SteamLoader:
    """
    Responsável por carregar os dados do arquivo CSV
    e transformá-los em objetos da classe Game.

    """
    def __init__(self, filename):
        """
        Inicializa o carregador.

        Args:
            filename (str): Caminho do arquivo CSV.

        """
        self.filename = filename

    def load_games(self):
        """
        Lê o arquivo CSV e cria uma lista de objetos Game.

        Returns:
            list[Game]: Lista contendo todos os jogos.

        Raises:
            SteamFileError: Caso o arquivo não seja encontrado.

        """

        games = []

        try:

            with open(self.filename, encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    game = Game(
                        row["AppID"],
                        row["Name"],
                        row["Release date"],
                        row["Price"]
                    )

                    games.append(game)

            return games

        except FileNotFoundError:
            raise SteamFileError(
                f"Arquivo não encontrado: {self.filename}"
            )
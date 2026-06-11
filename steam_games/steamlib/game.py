
class Game:
    """
    Representa um jogo da plataforma Steam.

    Cada objeto Game armazena as informações necessárias para
    responder às consultas do projeto.    
    """
   
    def __init__(self, appid, name, release_date, price):     
        """
        Inicializa um objeto Game.

        """
        self.appid = appid
        self.name = name
        self.release_date = release_date

        try:
            self.price = float(price)
        except ValueError:
            self.price = 0.0

    
    @property
    def is_free(self):        
        """
        Verifica se o jogo é gratuito.

        Returns:
            bool: True se o preço for zero.

        """
        return self.price == 0
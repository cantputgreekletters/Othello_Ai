from incl.board import *

class BasePlayer:
    def __init__(self, entitled_piece : int) -> None:
        self.entitled_piece : int = entitled_piece
    
    def Play(self) -> None:
        """
        Virtual function
        """
        pass

class HumanPlayer(BasePlayer):
    def __init__(self, entitled_piece : int) -> None:
        super().__init__(entitled_piece)

    print("chimken")
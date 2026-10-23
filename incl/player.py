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

    @staticmethod
    def _input() -> tuple[int, int]: #returns i,j in [0, BOARD_SIZE - 1]
        while True:
            try:
                inp1 = int(input("Give row: "))       
            except ValueError:
                continue
            if(inp1 >= 0 and inp1 < BOARD_SIZE):
                break

        while True:
            try:
                inp2 = int(input("Give col: "))       
            except ValueError:
                continue
            if(inp2 >= 0 and inp2 < BOARD_SIZE):
                break

        return (inp1, inp2)
    
    def Play(self) -> None:
        if(self.entitled_piece == BOARD_BLACK):
            selected_legal_moves = BOARD_BLACK_LEGAL_MOVES
        elif(self.entitled_piece == BOARD_WHITE):
            selected_legal_moves = BOARD_WHITE_LEGAL_MOVES    
        else:
            selected_legal_moves = []

        if(len(selected_legal_moves)) == 0: return

        inp : tuple[int, int] = self._input()
        
        while inp not in selected_legal_moves:
            print("The move you picked is not legal")
            inp : tuple[int, int] = self._input()
        row,col = inp
        PlayPiece(BOARD, self.entitled_piece, row, col)
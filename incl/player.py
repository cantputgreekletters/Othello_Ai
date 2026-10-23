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
        def _get_input(msg : str) -> int:
            while True:
                try:
                    inp = int(input(msg))       
                except ValueError:
                    continue
                if(inp >= 0 and inp < BOARD_SIZE):
                    break
            
            return inp
        
        row : int = _get_input("Give row: ")
        col : int = _get_input("Give col: ")
        
        return (row, col)
    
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
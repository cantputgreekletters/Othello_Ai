from incl.player import *

class AiPlayer(BasePlayer):
    def __init__(self, entitled_piece: int,max_depth: int) -> None:
        super().__init__(entitled_piece)
        self.max_depth = max_depth  # how many moves ahead the ai looks.
        self.visited_nodes = 0  # boards visited by the last search, to compare minimax with alpha-beta.

    def minimax(self, board: BOARD) -> Move
        self.visited_nodes = 0
        if self.entitled_piece== BOARD_BLACK:
            # if ai black, then it wants to MAXimize the value of the heuristic.
            return self.max_value(board, 0 -INF, INF)  # GAP 9: X is MAX, and the current board is at depth 0
        else: # if ai white, then it wants to MINimize the value of the heuristic.
            return self.min_value(board, 0 -INF, INF) #I think we need this -inf , inf for a-b 


    def max_value(self, board: BOARD, depth: int, alpha: float, beta: float) -> Move:
        """The best move for MAX (X) on the board, together with its minimax value."""
        self.visited_nodes += 1

        return max_move

    # min_value works like max_value, the other way round.
    def min_value(self, board: Board, depth: int) -> Move:
        """The best move for MIN (O) on the board, together with its minimax value."""
        self.visited_nodes += 1

        return min_move



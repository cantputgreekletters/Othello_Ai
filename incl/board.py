from incl.game_states import *
from typing import Generator
from copy import deepcopy
#Constants
BOARD_SIZE : int = 8

BOARD_EMPTY : int = 0
BOARD_WHITE : int = 1
BOARD_BLACK : int = 2
#/Constants

BOARD : list[list[int]] = [None] * BOARD_SIZE # pyright: ignore[reportAssignmentType]
BOARD_LEGAL_MOVES : dict[int, list[tuple[int, int]]] = {
    BOARD_WHITE : [],
    BOARD_BLACK : []
}

def InitBoard() -> None:
    global BOARD
    for i in range(BOARD_SIZE):
        BOARD[i] = [BOARD_EMPTY] * BOARD_SIZE
    
    BOARD[3][3] = BOARD_WHITE
    BOARD[4][4] = BOARD_WHITE

    BOARD[3][4] = BOARD_BLACK
    BOARD[4][3] = BOARD_BLACK

def DrawBoard(playing_piece : int) -> None:
    global BOARD

    assert playing_piece in (BOARD_WHITE, BOARD_BLACK)
    characters = ("", "⭕", "🟡")
    legal_move_char : str = characters[playing_piece]
    selected_legal_moves : list[tuple[int, int]] = BOARD_LEGAL_MOVES[playing_piece]
    
    final_string : str = "".join(
        map(
            lambda x: f"  {x}",list(range(0, 8))
            )
        ) + "\n"
    header = " "+"+--" * BOARD_SIZE
    header += "+"

    board_charachers = ("  ", "⚪", "🔴")

    for row_idx, row in enumerate(BOARD):
        final_string += header + '\n'
        str_ : str = "|"

        for cold_idx, val in enumerate(row):
            char : str = " "

            if((row_idx, cold_idx) in selected_legal_moves):
                char = legal_move_char
            else:
                char = board_charachers[val]

            char += "|"
            str_ += char

        final_string += f"{row_idx}{str_}\n"

    final_string += header + '\n'

    print("\033[2J\033[H", end="") #clears the terminal, does not work on all terminals though
    print(final_string)


def _FindLegalDirections(row : int, col : int, piece_color : int, board : list[list[int]] | None = None) -> Generator[tuple[int, int]]:
    assert row >= 0 and row < 8
    assert col >= 0 and col < 8
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]

    if(board is None):
        board = BOARD

    opposite_piece = 3-piece_color
    for i in [-1,0,1]:
        for j in [-1,0,1]:
            if (row+i) < 0 or (row+i) >= 8 or (col + j)< 0 or (col + j)>=8:
                continue
            if board[row + i][col + j] != opposite_piece: continue#checks if theres opposite pieces near to convert                      
            has_empty_space : bool = False 
            is_out_of_bounds : bool
            for k in range(2,8):
                #in the same direction as we found the opposite piece we need to check if theres a current color piece at the end of it 
                #[-1,-1] top left 
                #[-1, 0] up
                #[-1, 1] top right
                #[ 0,-1] left
                #[ 0, 1] right
                #[ 1,-1] bottom left
                #[ 1, 0] down
                #[ 1, 1] bottom right

                is_out_of_bounds = (row+i*k) < 0 or (row+i*k) >= 8 or (col + j*k)< 0 or (col + j*k)>=8
                if has_empty_space or is_out_of_bounds:
                    break

                if board[row + i*k][col + j*k] == piece_color:
                    yield (i, j)
                    break
                elif board[row + i*k][col + j*k] == BOARD_EMPTY:
                    has_empty_space = True


def _IsLegalMove(row : int, col : int, piece_color : int, board : list[list[int]] | None = None) -> bool:
    assert row >= 0 and row < 8
    assert col >= 0 and col < 8
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]

    if(board is None):
        board = BOARD
    
    if(board[row][col] != BOARD_EMPTY):
        return False

    for _ in _FindLegalDirections(row, col, piece_color, board):
        return True

    return False

#TODO kill the child (check if correct)
def get_children(self,piece_color,board:list[list[int]]|None= None ) -> list[tuple[int, int, list[list[int]]]]:# list of row, col, boards
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]
    children = []
    if(board is None):
        board = BOARD
    for row in range(8):
        for col in range(8):
            if _IsLegalMove(row, col,piece_color,board):
                child = deepcopy(board) # a copy of this board 
                PlayPiece(row,col,piece_color,child)  # play piece on the child
                children.append(row, col, child)
    return children

def FindLegalMoves(piece_color : int, white_legal_moves : list[tuple[int, int]] | None = None, black_legal_moves : list[tuple[int, int]] | None = None) -> None:
    assert piece_color in (BOARD_WHITE, BOARD_BLACK)

    global BOARD_WHITE_LEGAL_MOVES, BOARD_BLACK_LEGAL_MOVES

    if white_legal_moves is None:
        white_legal_moves = BOARD_LEGAL_MOVES[BOARD_WHITE]
    
    if black_legal_moves is None:
        black_legal_moves = BOARD_LEGAL_MOVES[BOARD_BLACK]


    if(piece_color == BOARD_WHITE):
        selected_board = white_legal_moves
    else:
        selected_board = black_legal_moves

    selected_board.clear()

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if(not _IsLegalMove(row, col, piece_color)): continue
            
            selected_board.append((row, col))

def _FlipPiece(board : list[list[int]], row : int, col : int) -> None:
    val : int = board[row][col]
    if(val == BOARD_EMPTY):
        print("Tried to flip empty board piece")
        return
    board[row][col] = 3 - val    

def PlayPiece(row : int, col : int, piece_color : int, board : list[list[int]] | None = None) -> None:
    assert row >= 0 and row < 8
    assert col >= 0 and col < 8
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]

    if(board is None):
        board = BOARD

    rev_piece = 3 - piece_color

    directions : Generator[tuple[int, int]] = _FindLegalDirections(row, col, piece_color, board)
    for direction in directions:
        new_row = row + direction[0]
        new_col = col + direction[1]
        while board[new_row][new_col] == rev_piece:
            _FlipPiece(board, new_row, new_col)
            
            new_row = row + direction[0]
            new_col = col + direction[1]

def CheckGameStates(turn : int) -> list[GameState]:
    #TODO missing logic 
    states : list[GameState] = []
    FindLegalMoves(BOARD_WHITE)
    FindLegalMoves(BOARD_BLACK)

    skip_states = {
        BOARD_WHITE : WhitePlayerSkip,
        BOARD_BLACK : BlackPlayerSkip
    }

    if(len(BOARD_LEGAL_MOVES[turn]) == 0):
        states.append(skip_states[turn])
    
    full_board_cond : bool = sum([BOARD_EMPTY in row for row in BOARD]) > 0
    if(full_board_cond):
        states.append(GameEndedState())

    return states

def evaluate(self) -> int:
#TODO add non stupid evaluation weights 
    WEIGHTS = [
        [100, -10,  10,  10,  10,  10, -10, 100],
        [-10, -10, -10, -10, -10, -10, -10, -10],
        [ 10, -10,   1,   1,   1,   1, -10,  10],
        [ 10, -10,   1,   0,   0,   1, -10,  10],
        [ 10, -10,   1,   0,   0,   1, -10,  10],
        [ 10, -10,   1,   1,   1,   1, -10,  10],
        [-10, -10, -10, -10, -10, -10, -10, -10],
        [100, -10,  10,  10,  10,  10, -10, 100],]   
    score = 0
    for row in range(8):
        for col in range(8):
            if self.grid[row][col] == BOARD_BLACK:#weights are from blacks perspective 
                #positive score: good for black
                #negative score: good for white
                score += WEIGHTS[row][col]
            elif self.grid[row][col] == BOARD_WHITE:
                score -= WEIGHTS[row][col]
    return score


if __name__ == "__main__":
    InitBoard()
    FindLegalMoves(BOARD_WHITE)
    print(BOARD_LEGAL_MOVES)
    DrawBoard(BOARD_WHITE)
from incl.game_states import *
from typing import Generator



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
    characters = ("", "🟡", "⭕")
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


def IsLegalMove(row : int, col : int, piece_color : int, board : list[list[int]] | None = None) -> bool:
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

def has_moves(self, piece_color, board) -> bool: #for child boards
    return any(IsLegalMove(r, c, piece_color, board)
               for r in range(8) for c in range(8))

def FindLegalMoves(piece_color : int, legal_moves : dict[int, list[tuple[int, int]]] | None = None) -> None:
    assert piece_color in (BOARD_WHITE, BOARD_BLACK)

    global BOARD_WHITE_LEGAL_MOVES, BOARD_BLACK_LEGAL_MOVES
    
    if legal_moves is None:
        legal_moves = BOARD_LEGAL_MOVES

    selected_board = legal_moves[piece_color]

    selected_board.clear()

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if(not IsLegalMove(row, col, piece_color)): continue
            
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

    board[row][col] = piece_color

    rev_piece = 3 - piece_color

    directions : Generator[tuple[int, int]] = _FindLegalDirections(row, col, piece_color, board)
    for direction in directions:
        new_row = row + direction[0]
        new_col = col + direction[1]
        while board[new_row][new_col] == rev_piece:
            _FlipPiece(board, new_row, new_col)
            
            new_row = row + direction[0]
            new_col = col + direction[1]

def CheckGameStates(piece_color : int, board : list[list[int]] | None = None, legal_moves : dict[int, list[tuple[int, int]]] | None = None) -> set[GameState]:
    #TODO missing logic 

    if(board is None):
        board = BOARD

    if legal_moves is None:
        legal_moves = BOARD_LEGAL_MOVES

    states : set[GameState] = set({})
    
    FindLegalMoves(BOARD_WHITE, legal_moves)
    FindLegalMoves(BOARD_BLACK, legal_moves)

    skip_states = {
        BOARD_WHITE : WhitePlayerSkip,
        BOARD_BLACK : BlackPlayerSkip
    }

    if(len(BOARD_LEGAL_MOVES[piece_color]) == 0):
        states.add(skip_states[piece_color])
    
    full_board_cond : bool = sum([BOARD_EMPTY in row for row in board]) == 0
    no_available_moves : bool = WhitePlayerSkip in states and BlackPlayerSkip in states
    if(full_board_cond or no_available_moves):
        states.add(GameEndedState())
        states.add(TerminalState())

    return states

def evaluate(board: list[list[int]]) -> int:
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
            if board[row][col] == BOARD_BLACK:#weights are from blacks perspective 
                #positive score: good for black
                #negative score: good for white
                score += WEIGHTS[row][col]
            elif board[row][col] == BOARD_WHITE:
                score -= WEIGHTS[row][col]
    return score


if __name__ == "__main__":
    InitBoard()
    FindLegalMoves(BOARD_WHITE)
    print(BOARD_LEGAL_MOVES)
    DrawBoard(BOARD_WHITE)
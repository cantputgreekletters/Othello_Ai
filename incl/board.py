from incl.game_states import *


#Constants
BOARD_SIZE : int = 8

BOARD_EMPTY : int = 0
BOARD_WHITE : int = 1
BOARD_BLACK : int = 2
#/Constants

BOARD : list[list[int]] = [None] * BOARD_SIZE # pyright: ignore[reportAssignmentType]
BOARD_WHITE_LEGAL_MOVES : list[tuple[int, int]] = []
BOARD_BLACK_LEGAL_MOVES : list[tuple[int, int]] = []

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

    legal_move_char : str
    selected_legal_moves : list[tuple[int, int]]
    if(playing_piece == BOARD_BLACK):
        selected_legal_moves = BOARD_BLACK_LEGAL_MOVES
        legal_move_char = "⭕"
    elif(playing_piece == BOARD_WHITE):
        selected_legal_moves = BOARD_WHITE_LEGAL_MOVES
        legal_move_char = "🟡"
    else:
        selected_legal_moves = []
        legal_move_char = ""

    final_string : str = "".join(
        map(
            lambda x: f"  {x}",list(range(0, 8))
            )
        ) + "\n"
    header = " "+"+--" * BOARD_SIZE
    header += "+"

    for row_idx, row in enumerate(BOARD):
        final_string += header + '\n'
        str_ : str = "|"

        for cold_idx, val in enumerate(row):
            char : str = " "
            if val == BOARD_EMPTY:
                char = "  "
            elif val == BOARD_WHITE:
                char = "⚪"
            elif val == BOARD_BLACK:
                char = "🔴" #terminal is black usually
            elif((row_idx, cold_idx) in selected_legal_moves):
                char = legal_move_char
            else:
                char = "e" #e for error
                        

            char += "|"
            str_ += char

        final_string += f"{row_idx}{str_}\n"

    final_string += header + '\n'

    print("\033[2J\033[H", end="") #clears the terminal, does not work on all terminals though
    print(final_string)

def _IsLegalMove(row : int, col : int, piece_color : int, board : list[list[int]] | None = None) -> bool:
    assert row >= 0 and row < 8
    assert col >= 0 and col < 8
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]

    if(not board):
        board = BOARD
        if piece_color == BOARD_BLACK:
            for i in [-1,0,1]:
                for j in [-1,0,1]:
                    if board[row + i][col + j]==  BOARD_WHITE:#checks if theres white pieces near to convert to black
                        has_empty_space = False 
                        for k in range(2,8):
                        #[-1,-1] top left 
                        #[-1, 0] up
                        #[-1, 1] top right
                        #[ 0,-1] left
                        #[ 0, 1] right
                        #[ 1,-1] bottom left
                        #[ 1, 0] down
                        #[ 1, 1] bottom right
                        #in the same direction as we found the white piece we need to check if theres a black piece at the end of it 
                            if has_empty_space == True:
                                break
                            if (row+i*k) <= 0 or (row+i*k) > 8 or (col + j*k)<= 0 or (col + j*k)>8:
                                pass
                                if board[row + i*k][col + j*k]==  BOARD_BLACK:
                                    return True
                                elif board[row + i*k][col + j*k]==  BOARD_EMPTY:
                                    has_empty_space = True
        elif piece_color == BOARD_WHITE:
            for i in [-1,0,1]:
                for j in [-1,0,1]:
                    if board[row + i][col + j]==  BOARD_BLACK:#checks if theres white pieces near to convert to black
                        has_empty_space = False 
                        for k in range(2,8):
                        #[-1,-1] top left 
                        #[-1, 0] up
                        #[-1, 1] top right
                        #[ 0,-1] left
                        #[ 0, 1] right
                        #[ 1,-1] bottom left
                        #[ 1, 0] down
                        #[ 1, 1] bottom right
                        #in the same direction as we found the white piece we need to check if theres a black piece at the end of it 
                            if has_empty_space == True:
                                break
                            if (row+i*k) <= 0 or (row+i*k) > 8 or (col + j*k)<= 0 or (col + j*k)>8:
                                pass
                                if board[row + i*k][col + j*k]==  BOARD_WHITE:
                                    return True
                                elif board[row + i*k][col + j*k]==  BOARD_EMPTY:
                                    has_empty_space = True
        return False

    return False

def FindLegalMoves(piece_color : int, white_legal_moves : list[tuple[int, int]] | None = None, black_legal_moves : list[tuple[int, int]] | None = None) -> None:
    global BOARD_WHITE_LEGAL_MOVES, BOARD_BLACK_LEGAL_MOVES
    if not white_legal_moves:
        white_legal_moves = BOARD_WHITE_LEGAL_MOVES
    
    if not black_legal_moves:
        black_legal_moves = BOARD_BLACK_LEGAL_MOVES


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
    if(val == BOARD_WHITE):
        board[row][col] = BOARD_BLACK
    elif(val == BOARD_BLACK):
        board[row][col] = BOARD_WHITE
    else:
        print("Tried to flip empty board piece")
        return

def PlayPiece(board : list[list[int]], piece_color : int, row : int, col : int) -> None:
    assert row >= 0 and row < 8
    assert col >= 0 and col < 8
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]

    #TODO add logic to playing the piece

def CheckGameState() -> GameState:
    """
    Returns true if the board signifies that the game is over.
    """
    #TODO implement game state checking
    return NullGameState()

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
    print(BOARD_WHITE_LEGAL_MOVES)
    DrawBoard(BOARD_WHITE)
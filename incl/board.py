from incl.game_states import *


#Constants
BOARD_SIZE : int = 8

BOARD_EMPTY = 0
BOARD_WHITE = 1
BOARD_BLACK = 2
#/Constants

BOARD : list[list[int]] = [None] * BOARD_SIZE # pyright: ignore[reportAssignmentType]
BOARD_WHITE_LEGAL_MOVES : list[tuple[int, int]] = []
BOARD_BLACK_LEGAL_MOVES : list[tuple[int, int]] = []

class TextColor:
    RESET = "\033[0m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    BOLD = "\033[1m"
    BROWN = "\033[38;2;150;75;0m"
    DARK_BROWN = "\033[38;2;90;45;10m"
    TAN = "\033[38;2;210;180;140m"
    BEIGE = "\033[38;2;245;245;220m"
    ORANGE = "\033[38;2;255;140;0m"
    PINK = "\033[38;2;255;105;180m"
    GOLD = "\033[38;2;255;215;0m"
    LIME = "\033[38;2;50;205;50m"
    TEAL = "\033[38;2;0;128;128m"
    NAVY = "\033[38;2;0;0;128m"
    CORAL = "\033[38;2;255;127;80m"
    LAVENDER = "\033[38;2;181;126;220m"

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
    #TODO SHOW LEGAL MOVES
    final_string : str = TextColor.TAN
    header = "+--" * BOARD_SIZE
    header += "+"
    for row in BOARD:
        final_string += header + '\n'
        str_ : str = "|"
        for val in row:
            char : str = " "
            if val == BOARD_EMPTY:
                char = "  "
            elif val == BOARD_WHITE:
                char = "⚪"
            elif val == BOARD_BLACK:
                char = "🔴" #terminal is black usually
            else:
                char = "e" #e for error
            char += "|"
            str_ += char
        final_string += str_ + '\n'
    final_string += header + TextColor.RESET + '\n'
    print("\033[2J\033[H", end="") #clears the terminal, does not work on all terminals though
    print(final_string)

def _IsLegalMove(row : int, col : int, piece_color : int) -> bool:
    assert row >= 0 and row < 8
    assert col >= 0 and col < 8
    assert piece_color in [BOARD_BLACK, BOARD_WHITE]

    #TODO Check what is a legal move and what is not.

    return False

def FindLegalMoves(piece_color : int) -> None:
    global BOARD_WHITE_LEGAL_MOVES, BOARD_BLACK_LEGAL_MOVES

    if(piece_color == BOARD_WHITE):
        selected_board = BOARD_WHITE_LEGAL_MOVES
    else:
        selected_board = BOARD_BLACK_LEGAL_MOVES

    selected_board.clear()

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if(not _IsLegalMove(row, col, piece_color)): continue
            
            selected_board.append((row, col))


def CheckGameState() -> GameState:
    """
    Returns true if the board signifies that the game is over.
    """
    return NullGameState()

if __name__ == "__main__":
    InitBoard()
    DrawBoard(BOARD_WHITE)
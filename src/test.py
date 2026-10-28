from incl.board import *

def Test1() -> None:
    InitBoard()

    for i in range(1, 4):
        BOARD[i][4] = BOARD_BLACK

    for i in range(2, 6):
        BOARD[i][i] = BOARD_WHITE

    for i in range(3, 6):
        BOARD[i][i - 1] = BOARD_BLACK

    FindLegalMoves(BOARD_WHITE)
    DrawBoard(BOARD_WHITE)
    input()
    FindLegalMoves(BOARD_BLACK)
    DrawBoard(BOARD_BLACK)

    print(BOARD_WHITE_LEGAL_MOVES)
    print(BOARD_BLACK_LEGAL_MOVES)



TESTS = {
    1 : Test1
}

def Main() -> None:
    test = TESTS[1]
    test()

if __name__ == "__main__":
    Main()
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

def _test_selector() -> int:
    max_tests : int = 1
    print("1. Legality output checker")
    while True:
        try:
            inp = int(input("Choose test: "))
        except ValueError:
            print("Give integer number")
            continue

        if(inp > 0 and inp <= max_tests):
            return inp
        print("Invalid input")

def Main() -> None:
    idx = _test_selector()
    test = TESTS[idx]
    test()

if __name__ == "__main__":
    Main()
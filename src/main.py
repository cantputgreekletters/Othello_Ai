from incl.game_states import *
from incl.board import *
from incl.player import *
from incl.ai import *

Player1 : BasePlayer | None = None 
Player2 : BasePlayer | None = None 

GameRunning : bool = True
message_buffer : str | None = None

def HandleState(states : list[GameState]) -> None:
    global GameRunning, message_buffer

    if(GameEndedState in states):
        GameRunning = False

def PrintTokens() -> None:
    #Count tokens
    black : int = 0
    white : int = 0
    for row in BOARD:
        for val in row:
            black += val == BOARD_BLACK
            white += val == BOARD_WHITE

    print(f"White = {white}, Black = {black}")

def GameLoop() -> None:
    assert Player1 != None
    assert Player2 != None
    assert Player1.entitled_piece != Player2.entitled_piece
    
    state : list[GameState] = CheckGameStates(Player1.entitled_piece)
    while(GameRunning):
        DrawBoard(Player1.entitled_piece)
        PrintTokens()

        Player1.Play()
        state = CheckGameStates(Player2.entitled_piece) #calculates the legal moves
        HandleState(state)

        DrawBoard(Player2.entitled_piece)
        PrintTokens()

        Player2.Play()
        state = CheckGameStates(Player1.entitled_piece) #calculates the legal moves
        HandleState(state)

    if(message_buffer):
        print(message_buffer)

    DrawBoard(BOARD_EMPTY)
    PrintTokens()

def _tf_input(msg : str) -> bool:
    while True:
        inp = input(f"{msg}. Y(es)/N(o)\n").lower() 
        if inp in ("yes", "y"):
            return True
        elif inp in ("no", "n"):
            return False
        
        print("Invalid option, try again")

def _depth_input() -> int:
    while True:
        depth= input("What is the max depth of the AI?")
        try:
            depth = int(depth)
        except ValueError:
            print("Invalid option, try again")
            continue
        if depth < 1:
            print("Depth must be at least 1.")
            continue
        return depth

AI_MAX_DEPTH: int = ask_max_depth()

def Main() -> None:
    global Player1, Player2
    AI_MAX_DEPTH : int = 5
    ai_choice : bool = _tf_input("Do you want to play against AI?")
    if ai_choice:
        player_play_1 : bool = _tf_input("Do you want to play first?")
        AI_MAX_DEPTH : int = _depth_input()
        if player_play_1:
            Player1 = HumanPlayer(BOARD_BLACK)
            Player2 = AiPlayer(BOARD_WHITE, AI_MAX_DEPTH)
        else:
            Player1 = AiPlayer(BOARD_BLACK, AI_MAX_DEPTH)
            Player2 = HumanPlayer(BOARD_WHITE)
    else:
        Player1 = HumanPlayer(BOARD_BLACK)
        Player2 = HumanPlayer(BOARD_WHITE)

    GameLoop()


if __name__ == "__main__":
    Main()
from incl.game_states import *
from incl.board import *
from incl.player import *
from incl.ai import *

Player1 : BasePlayer | None = None 
Player2 : BasePlayer | None = None 

GameRunning : bool = True
message_buffer : str | None = None

def HandleState(state : GameState) -> None:
    global GameRunning, message_buffer

    if(state == GameEndedState):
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
    
    state : GameState
    while(GameRunning):
        FindLegalMoves(Player1.entitled_piece)
        DrawBoard(Player1.entitled_piece)
        PrintTokens()

        Player1.Play()
        state = CheckGameState()
        HandleState(state)

        FindLegalMoves(Player2.entitled_piece)
        DrawBoard(Player2.entitled_piece)
        PrintTokens()

        Player2.Play()
        state = CheckGameState()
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

def Main() -> None:
    global Player1, Player2
    
    AI_MAX_DEPTH : int = 5
    ai_choice : bool = _tf_input("Do you want to play against AI?")
    if ai_choice:
        player_play_1 : bool = _tf_input("Do you want to play first?")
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
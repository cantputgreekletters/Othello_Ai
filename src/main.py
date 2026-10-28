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

def Main() -> None:
    global Player1, Player2
    #TODO βάλε επιλογή του παίχτη 1) αν θέλει να παίξει εναντίον ai. 2) τι χρώμα να έχει.
    if ai_choice == YES :
        if turn/color_choice == 1:
            Player1 = HumanPlayer(BOARD_BLACK)
            Player2 = AiPlayer(BOARD_WHITE)
        elif turn/color_choice == 2:
            Player1 = AiPlayer(BOARD_BLACK)
            Player2 = HumanPlayer(BOARD_WHITE)
    elif ai_choice == NO:
        Player1 = HumanPlayer(BOARD_BLACK)
        Player2 = HumanPlayer(BOARD_WHITE)


if __name__ == "__main__":
    Main()
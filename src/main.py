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

    if(state in (GameEndedState, Player1WinsState, Player2WinsState)):
        GameRunning = False

        if(state == Player1WinsState):
            message_buffer = "Player 1 wins!"
        if(state == Player2WinsState):
            message_buffer = "Player 2 wins!"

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
    Player1 = HumanPlayer(BOARD_WHITE)
    Player2 = AiPlayer(BOARD_BLACK)


if __name__ == "__main__":
    Main()
class GameState:
    def __eq__(self, value: object) -> bool:
        return type(self) is value

class NullGameState(GameState):
    pass

class GameEndedState(GameState):
    pass

class Player1WinsState(GameState):
    pass

class Player2WinsState(GameState):
    pass

if __name__ == "__main__":
    state : GameState = NullGameState()
    print(state == NullGameState)
    print(state == GameEndedState)
    print(state == GameState)

    """
    Should be:
    true
    false
    false
    """
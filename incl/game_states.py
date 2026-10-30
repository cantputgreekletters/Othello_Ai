class GameState:
    def __eq__(self, value: object) -> bool:
        return type(self) is value

class WhitePlayerSkip(GameState):
    pass

class BlackPlayerSkip(GameState):
    pass

class GameEndedState(GameState):
    pass


if __name__ == "__main__":
    state : GameState = GameEndedState()
    print(state == GameEndedState)
    print(state == GameState)

    """
    Should be:
    true
    false
    """
class GameState:
    def __eq__(self, value: object) -> bool:
        #Needed for checking if a state is in a list
        return type(self) is value

    def __hash__(self):
        #Needed for sets
        return hash(type(self))

class WhitePlayerSkip(GameState):
    pass

class BlackPlayerSkip(GameState):
    pass

class TerminalState(GameState):
    """
    Terminal state is when both players have no valid moves
    """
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
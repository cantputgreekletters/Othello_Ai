from incl.player import *
from incl.board import *
from random import random
from copy import deepcopy

import math

from dataclasses import dataclass
@dataclass
class Move:
    row: int = -1
    col: int = -1
    piece_color: int = 0
    board: list[list[int]] | None = None
    value: float = 0 

class AiPlayer(BasePlayer):
    def __init__(self, entitled_piece: int,max_depth: int) -> None:
        super().__init__(entitled_piece)
        self.max_depth = max_depth  # how many moves ahead the ai looks.
        self.visited_nodes = 0  # boards visited by the last search, to compare minimax with alpha-beta.

    def get_children(self, piece_color,board:list[list[int]]|None= None ) -> list[tuple[int, int, list[list[int]]]]:# list of row, col, boards
        assert piece_color in [BOARD_BLACK, BOARD_WHITE]
        children = []
        if(board is None):
            board = BOARD
        for row in range(8):
            for col in range(8):
                if IsLegalMove(row, col,piece_color,board):
                    child = deepcopy(board) # a copy of this board 
                    PlayPiece(row,col,piece_color,child)  # play piece on the child
                    children.append((row, col, child))
        return children

    def minimax(self, board: list[list[int]]) -> Move:
        self.visited_nodes = 0
        if self.entitled_piece== BOARD_BLACK:
            # if ai black (P1), then it wants to MAXimize the value of the heuristic.
            return self.max_value(board, 0, -math.inf, math.inf)  #-inf , inf for a , b 
        else: # if ai white (P2), then it wants to MINimize the value of the heuristic.
            return self.min_value(board, 0, -math.inf, math.inf) 

    def max_value(self, board: list[list[int]] , depth: int, alpha: float, beta: float) -> Move:
        self.visited_nodes += 1
        states : set[GameState] = CheckGameStates(BOARD_WHITE, board, {BOARD_WHITE : [], BOARD_BLACK : []})
        if TerminalState in states or depth == self.max_depth:
            return Move(value=evaluate(board)) 
        max_move = Move(value=-math.inf)
        children = self.get_children(BOARD_BLACK, board)#because max is from blacks perspective
        if not children:#no children = no moves = forced pass
            return Move(value=self.min_value(board, depth + 1, alpha, beta).value)
        for row, col, child in children:
            move = self.min_value(child, depth + 1, alpha, beta)
            if move.value > max_move.value or (move.value == max_move.value and random() < 0.5):#random move if equal value
                max_move = Move(row, col,BOARD_BLACK,board,move.value)
            alpha = max(alpha, max_move.value)#raise MAX's guaranteed value
            if alpha >= beta: # MIN will never allow this branch-> murder
                break
        return max_move

    # min_value works like max_value, the other way round.
    def min_value(self, board: list[list[int]] , depth: int, alpha: float, beta: float) -> Move:
        self.visited_nodes += 1
        states : set[GameState] = CheckGameStates(BOARD_WHITE, board, {BOARD_WHITE : [], BOARD_BLACK : []})
        if TerminalState in states or depth == self.max_depth:
            return Move(value=evaluate(board)) 
        
        min_move = Move(value=math.inf)
        children = self.get_children(BOARD_WHITE, board)#because max is from blacks perspective
        if not children:#no children = no moves = forced pass
            return Move(value=self.max_value(board, depth + 1, alpha, beta).value)
        for row, col, child in children:
            move = self.max_value(child, depth + 1, alpha, beta)
            if move.value < min_move.value or (move.value == min_move.value and random() < 0.5):#random move if equal value
                min_move = Move(row, col,BOARD_WHITE,board,move.value)
            beta = min(beta, min_move.value)#raise MIN's guaranteed value
            if alpha >= beta: # MAX will never allow this branch-> murder
                break
        return min_move
    
    def Play(self) -> None:
        move = self.minimax(BOARD)
        if (move.row, move.col) != (-1, -1):#(-1,-1) means pass
            if(move.board is None):
                PlayPiece(move.row, move.col, move.piece_color)
            else:
                PlayPiece(move.row, move.col, move.piece_color, move.board)




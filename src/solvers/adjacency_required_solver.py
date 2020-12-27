from src.board import Board
from src.solvers.solver import Solver


class AdjacencyRequiredSolver(Solver):
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int)]) -> (dict[(int, int): set[str]], str):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        for (column, row), value in squares.items():
            if value is not None:
                if 'U' in value:
                    up_one_row = row - 1
                    up_one_location = (column, up_one_row)
                    if up_one_row >= 0 and up_one_location not in squares.keys():
                        return {up_one_location: {}}, f'{up_one_location} Q ARS'
                if 'D' in value:
                    down_one_row = row + 1
                    down_one_location = (column, down_one_row)
                    if down_one_row < board_height and down_one_location not in squares.keys():
                        return {down_one_location: {}}, f'{down_one_location} Q ARS'
                if 'L' in value:
                    left_one_column = column - 1
                    left_one_location = (left_one_column, row)
                    if left_one_column >= 0 and left_one_location not in squares.keys():
                        return {left_one_location: {}}, f'{left_one_location} Q ARS'
                if 'R' in value:
                    right_one_column = column + 1
                    right_one_location = (right_one_column, row)
                    if right_one_column < board_width and right_one_location not in squares.keys():
                        return {right_one_location: {}}, f'{right_one_location} Q ARS'

        return {}, None

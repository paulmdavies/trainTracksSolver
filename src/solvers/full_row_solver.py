from src.board import Board


class FullRowSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)

        new_squares = {}
        for row_index in range(len(self.board.row_numbers)):
            row_number = self.board.row_numbers[row_index]
            if row_number == board_width:
                for column_index in range(board_width):
                    if squares.get((column_index, row_index)) is None:
                        new_squares[(column_index, row_index)] = {}
                return new_squares, f'-> {row_index} Q FRS'

        return {}, None

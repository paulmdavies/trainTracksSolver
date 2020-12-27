from src.board import Board


class CompleteRowSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.column_numbers)

        new_squares = {}
        for row_index in range(board_height):
            row_requirement = self.board.row_numbers[row_index]

            row_filled_count = 0
            for column_index in range(board_width):
                if (column_index, row_index) in squares and squares[(column_index, row_index)] is not None:
                    row_filled_count += 1

            if row_filled_count == row_requirement:
                for column_index in range(board_width):
                    if (column_index, row_index) not in squares:
                        new_squares[(column_index, row_index)] = None
                if new_squares != {}:
                    return new_squares, f'→ {row_index} X CRS'

        return {}, None

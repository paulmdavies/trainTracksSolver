from src.board import Board


class CompleteColumnRequirementSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.column_numbers)

        new_squares = {}
        for column_index in range(board_width):
            column_requirement = self.board.column_numbers[column_index]

            column_blocked_count = 0
            for row_index in range(board_height):
                if (column_index, row_index) in squares and squares[(column_index, row_index)] is None:
                    column_blocked_count += 1

            if board_height - column_blocked_count == column_requirement:
                for row_index in range(board_height):
                    if (column_index, row_index) not in squares:
                        new_squares[(column_index, row_index)] = {}
                if new_squares != {}:
                    return new_squares, f'↓ {column_index} Q CCRS'

        return {}, None

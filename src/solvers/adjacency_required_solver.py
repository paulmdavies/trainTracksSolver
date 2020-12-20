from src.board import Board


class AdjacencyRequiredSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        new_squares = {}
        for (column, row), value in squares.items():
            if 'U' in value:
                up_one_row = row - 1
                up_one_location = (column, up_one_row)
                if up_one_row >= 0 and up_one_location not in squares.keys():
                    new_squares[up_one_location] = {}
            if 'D' in value:
                down_one_row = row + 1
                down_one_location = (column, down_one_row)
                if down_one_row < board_height and down_one_location not in squares.keys():
                    new_squares[down_one_location] = {}
            if 'L' in value:
                right_one_column = column - 1
                right_one_location = (right_one_column, row)
                if right_one_column >= 0 and right_one_location not in squares.keys():
                    new_squares[right_one_location] = {}
            if 'R' in value:
                right_one_column = column + 1
                right_one_location = (right_one_column, row)
                if right_one_column < board_width and right_one_location not in squares.keys():
                    new_squares[right_one_location] = {}

        return squares | new_squares

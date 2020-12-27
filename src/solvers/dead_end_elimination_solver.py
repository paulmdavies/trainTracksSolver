from src.board import Board


class DeadEndEliminationSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        new_squares = {}
        for column in range(board_width):
            for row in range(board_height):
                if (column, row) not in squares.keys() or squares[(column, row)] == {}:
                    accessible_directions = set()

                    up_one_row = (row - 1)
                    if up_one_row >= 0:
                        up_one_square_location = (column, up_one_row)
                        if up_one_square_location not in squares.keys() or (squares[up_one_square_location] == {} or (squares[up_one_square_location] is not None and 'D' in squares[up_one_square_location])):
                            accessible_directions.add('U')

                    down_one_row = (row + 1)
                    if down_one_row < board_height:
                        down_one_square_location = (column, down_one_row)
                        if down_one_square_location not in squares.keys() or (squares[down_one_square_location] == {} or (squares[down_one_square_location] is not None and 'U' in squares[down_one_square_location])):
                            accessible_directions.add('D')

                    left_one_column = (column - 1)
                    if left_one_column >= 0:
                        left_one_square_location = (left_one_column, row)
                        if left_one_square_location not in squares.keys() or (squares[left_one_square_location] == {} or (squares[left_one_square_location] is not None and 'R' in squares[left_one_square_location])):
                            accessible_directions.add('L')

                    right_one_column = (column + 1)
                    if right_one_column < board_width:
                        right_one_square_location = (right_one_column, row)
                        if right_one_square_location not in squares.keys() or (squares[right_one_square_location] == {} or (squares[right_one_square_location] is not None and 'L' in squares[right_one_square_location])):
                            accessible_directions.add('R')

                    location = (column, row)
                    if len(accessible_directions) < 2:
                        new_squares[location] = None
                        return new_squares, f'{location} X DEES'

        return {}, None

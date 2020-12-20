from src.board import Board


class AdjacencyEliminationSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        new_squares = {}
        for (column, row), value in squares.items():
            print(f'({column}, {row}): {value}')
            if value == {}:
                accessible_directions = set()

                up_one_row = (row - 1)
                if up_one_row >= 0:
                    up_one_square_location = (column, up_one_row)
                    if up_one_square_location not in squares.keys() or squares[up_one_square_location] == {} or 'D' in squares[up_one_square_location]:
                        accessible_directions.add('U')

                down_one_row = (row + 1)
                if down_one_row < board_height:
                    down_one_square_location = (column, down_one_row)
                    if down_one_square_location not in squares.keys() or squares[down_one_square_location] == {} or 'U' in squares[down_one_square_location]:
                        accessible_directions.add('D')

                left_one_column = (column - 1)
                if left_one_column >= 0:
                    left_one_square_location = (left_one_column, row)
                    if left_one_square_location not in squares.keys() or squares[left_one_square_location] == {} or 'R' in squares[left_one_square_location]:
                        accessible_directions.add('L')

                right_one_column = (column + 1)
                if right_one_column < board_width:
                    right_one_square_location = (right_one_column, row)
                    if right_one_square_location not in squares.keys() or squares[right_one_square_location] == {} or 'L' in squares[right_one_square_location]:
                        accessible_directions.add('R')

                print(f'({column}, {row}): {accessible_directions}')
                if len(accessible_directions) == 2:
                    new_squares[(column, row)] = accessible_directions

        return squares | new_squares

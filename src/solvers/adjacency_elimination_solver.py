from src.board import Board


class AdjacencyEliminationSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        new_squares = {}
        for (column, row), value in squares.items():
            if value == {} and value is not None:
                accessible_directions, definite_directions = self.accessible_and_definite_directions(board_width, board_height,
                                                                                                     column, row, squares)

                location = (column, row)
                if len(definite_directions) == 2:
                    new_squares[location] = definite_directions
                    return new_squares, f'{location} {definite_directions} AES'
                if len(accessible_directions) == 2:
                    new_squares[location] = accessible_directions
                    return new_squares, f'{location} {accessible_directions} AES'

        return {}, None

    @staticmethod
    def accessible_and_definite_directions(board_width, board_height, column, row, squares):
        accessible_directions = set()
        definite_directions = set()
        up_one_row = (row - 1)
        if up_one_row >= 0:
            up_one_square_location = (column, up_one_row)
            if up_one_square_location not in squares.keys() or squares[up_one_square_location] == {}:
                accessible_directions.add('U')
            elif squares[up_one_square_location] is None:
                pass
            elif 'D' in squares.get(up_one_square_location, {}):
                accessible_directions.add('U')
                definite_directions.add('U')
        down_one_row = (row + 1)
        if down_one_row < board_height:
            down_one_square_location = (column, down_one_row)
            if down_one_square_location not in squares.keys() or squares[down_one_square_location] == {}:
                accessible_directions.add('D')
            elif squares[down_one_square_location] is None:
                pass
            elif 'U' in squares.get(down_one_square_location, {}):
                accessible_directions.add('D')
                definite_directions.add('D')
        left_one_column = (column - 1)
        if left_one_column >= 0:
            left_one_square_location = (left_one_column, row)
            if left_one_square_location not in squares.keys() or squares[left_one_square_location] == {}:
                accessible_directions.add('L')
            elif squares[left_one_square_location] is None:
                pass
            elif 'R' in squares.get(left_one_square_location, {}):
                accessible_directions.add('L')
                definite_directions.add('L')
        right_one_column = (column + 1)
        if right_one_column < board_width:
            right_one_square_location = (right_one_column, row)
            if right_one_square_location not in squares.keys() or squares[right_one_square_location] == {}:
                accessible_directions.add('R')
            elif squares[right_one_square_location] is None:
                pass
            elif 'L' in squares.get(right_one_square_location, {}):
                accessible_directions.add('R')
                definite_directions.add('R')
        return accessible_directions, definite_directions

from src.board import Board


class EndsOneSideColumnSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        end_column_indices = [column for ((column, row), item) in squares.items() if (column == 0 and item is not None and 'L' in item) or (row == 5 and item is not None and 'D' in item)]
        assert len(end_column_indices) == 2

        max_end_column_index = max(end_column_indices)

        for column_index in (range(max_end_column_index+1, self.board.column_count)):
            if self.board.column_numbers[column_index] == 2:
                for row_index in range(self.board.row_count):
                    location = (column_index, row_index)
                    if location in squares and squares[location] == {}:
                        left_right = {'L', 'R'}
                        return {location: left_right}, f'{location} {left_right} EOSCS'

        return {}, None

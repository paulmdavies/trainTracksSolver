from src.board import Board


class OneRequirementRemainingRowSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        for row_index in range(board_height):
            row_requirement = self.board.row_numbers[row_index]
            row_requirement_fulfilled_columns = []
            for column_index in range(board_width):
                location = (column_index, row_index)
                if location in squares.keys() and squares[location] is not None:
                    row_requirement_fulfilled_columns.append(column_index)

            if row_requirement - 1 == len(row_requirement_fulfilled_columns):
                row_requirement_unfulfilled_columns = [column_index for column_index in range(0,6) if column_index not in row_requirement_fulfilled_columns]

                for column_index in row_requirement_unfulfilled_columns:
                    location = (column_index, row_index)
                    if column_index - 1 not in row_requirement_fulfilled_columns and column_index + 1 not in row_requirement_fulfilled_columns:
                        if location not in squares.keys():
                            up_row = row_index - 1
                            up_location = (column_index, up_row)
                            up_possible = up_row >= 0 and (up_location not in squares.keys() or (squares[up_location] is not None and (squares[up_location] == {} or 'D' in squares[up_location])))
                            down_row = row_index + 1
                            down_location = (column_index, down_row)
                            right_possible = down_row < board_height and (down_location not in squares.keys() or (squares[down_location] is not None and (squares[down_location] == {} or 'U' in squares[down_location])))

                            if not (up_possible and right_possible):
                                return {location: None}, f'{location} X ORRRS'

        return {}, None


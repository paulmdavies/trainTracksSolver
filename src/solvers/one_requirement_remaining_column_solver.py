from src.board import Board


class OneRequirementRemainingColumnSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        board_width = len(self.board.row_numbers)
        board_height = len(self.board.row_numbers)

        for column_index in range(board_width):
            column_requirement = self.board.column_numbers[column_index]
            column_requirement_fulfilled_rows = []
            for row_index in range(board_height):
                location = (column_index, row_index)
                if location in squares.keys() and squares[location] is not None:
                    column_requirement_fulfilled_rows.append(row_index)

            if column_requirement - 1 == len(column_requirement_fulfilled_rows):
                column_requirement_unfulfilled_rows = [row_index for row_index in range(0,6) if row_index not in column_requirement_fulfilled_rows]

                for row_index in column_requirement_unfulfilled_rows:
                    location = (column_index, row_index)
                    if row_index - 1 not in column_requirement_fulfilled_rows and row_index + 1 not in column_requirement_fulfilled_rows:
                        if location not in squares.keys():
                            left_column = column_index - 1
                            left_location = (left_column, row_index)
                            left_possible = left_column >= 0 and (left_location not in squares.keys() or (squares[left_location] is not None and (squares[left_location] == {} or 'R' in squares[left_location])))
                            right_column = column_index + 1
                            right_location = (right_column, row_index)
                            right_possible = right_column < board_width and (right_location not in squares.keys() or (squares[right_location] is not None and (squares[right_location] == {} or 'L' in squares[right_location])))

                            if not (left_possible and right_possible):
                                return {location: None}, f'{location} X ORRCS'

        return {}, None


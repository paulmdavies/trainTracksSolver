import textwrap


class Board:
    def __init__(self, column_numbers: list[int], row_numbers: list[int]):
        self.row_numbers = row_numbers
        self.column_numbers = column_numbers
        self.row_count = len(self.row_numbers)
        self.column_count = len(self.column_numbers)

    @classmethod
    def load_compact(cls, raw_row: str):
        row = raw_row.split(',')
        name = list[0]
        column_numbers = [int(n) for n in textwrap.wrap(row[1], 1)]
        row_numbers = [int(n) for n in textwrap.wrap(row[2], 1)]
        raw_squares = textwrap.wrap(row[3], 4)
        squares = {}
        for row, column, direction1, direction2 in raw_squares:
            squares[(int(row), int(column))] = set([direction1, direction2])

        return name, Board(column_numbers, row_numbers), squares

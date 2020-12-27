from src.board import Board


class BoardPrinter:
    def __init__(self, board: Board):
        self.board = board

    def print(self, squares: dict[(int, int), set[str]], include_non_rails: bool):
        square_size = 3
        column_separator = '║'
        row_separator = '═'
        both_separator = '╬'

        def _row_border():
            board_width = len(self.board.row_numbers)
            return _join_with_ends([row_separator * square_size for _ in range(board_width)], both_separator)

        def _row(x: int) -> list[str]:
            row_lines = [[]] * square_size
            for y in range(len(self.board.column_numbers)):
                row_lines = [existing + [new] for existing, new in zip(row_lines, _square(y, x))]
            return [_join_with_ends(row_line, column_separator) for row_line in row_lines]

        def _square(x: int, y: int):
            if (x, y) in squares:
                square_contents = squares.get((x, y))
                if square_contents == {'D', 'L'}:
                    return ['──┐', '  │', '┐ │']
                elif square_contents == {'D', 'R'}:
                    return ['┌──', '│  ', '│ ┌']
                elif square_contents == {'U', 'L'}:
                    return ['┘ │', '  │', '──┘']
                elif square_contents == {'U', 'R'}:
                    return ['│ └', '│  ', '└──']
                elif square_contents == {'U', 'D'}:
                    return ['│ │'] * square_size
                elif square_contents == {'L', 'R'}:
                    return ['───', '   ', '───']
                elif square_contents == {} and include_non_rails:
                    return ['┌─┐', '│ │', '└─┘']
                elif square_contents == None and include_non_rails:
                    return ['\ /', ' X ', '/ \\']
                else:
                    return [' ' * square_size] * square_size
            else:
                return [' ' * square_size] * square_size

        def _join_with_ends(elements: list[str], separator: str):
            return separator.join([''] + elements + [''])

        board_str_lines = []
        for row_index in range(len(self.board.row_numbers)):
            board_str_lines.append(_row_border())
            board_str_lines.extend(_row(row_index))
        board_str_lines.append(_row_border())
        return '\n'.join(board_str_lines)

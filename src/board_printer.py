from src.board import Board
from src.solvers.adjacency_elimination_solver import AdjacencyEliminationSolver
from src.solvers.adjacency_required_solver import AdjacencyRequiredSolver
from src.solvers.full_row_solver import FullRowSolver


class BoardPrinter:
    def __init__(self, board: Board):
        self.board = board

    def print(self, squares: dict[(int, int), set[str]]):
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
            elif square_contents == {}:
                return ['┌─┐', '│ │', '└─┘']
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


if __name__ == '__main__':
    board = Board([5, 3, 4, 2, 5, 4], [3, 4, 3, 2, 6, 5])

    solvers = [
        FullRowSolver(board),
        AdjacencyRequiredSolver(board),
        AdjacencyEliminationSolver(board)
    ]

    squares = {
        (0, 3): {'U', 'L'},
        (2, 5): {'D', 'L'},
        (4, 4): {'D', 'L'},
    }

    while True:
        loop_start_squares = squares
        for solver in solvers:
            squares = solver.solve(squares)
        if loop_start_squares == squares:
            break

    print(
        BoardPrinter(
            board
        ).print(
            squares
        )
    )

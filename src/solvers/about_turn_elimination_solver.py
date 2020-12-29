from solvers.adjacency_elimination_solver import AdjacencyEliminationSolver
from src.board import Board


class AboutTurnEliminationSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        for column_index in range(self.board.column_count):
            for row_index in range(self.board.row_count):
                location = (column_index, row_index)
                up_location = (column_index, row_index - 1)
                down_location = (column_index, row_index + 1)
                left_location = (column_index - 1, row_index)
                right_location = (column_index + 1, row_index)

                if squares.get(location, {}) == {'R', 'D'} and squares.get(down_location, {}) == {'R', 'U'}:
                    right_accessible_directions, _ = AdjacencyEliminationSolver.accessible_and_definite_directions(self.board.column_count,
                                                                                                             self.board.row_count,
                                                                                                             column_index + 1, row_index, squares)

                    right_accessible_directions_without_down = right_accessible_directions - {'D'}
                    if len(right_accessible_directions_without_down) == 2:
                        return {right_location: right_accessible_directions_without_down}, f'{right_location} {right_accessible_directions_without_down} ATES'

                if squares.get(location, {}) == {'L', 'D'} and squares.get(down_location, {}) == {'L', 'U'}:
                    left_accessible_directions, _ = AdjacencyEliminationSolver.accessible_and_definite_directions(self.board.column_count,
                                                                                                             self.board.row_count,
                                                                                                             column_index - 1, row_index, squares)

                    left_accessible_directions_without_down = left_accessible_directions - {'D'}
                    if len(left_accessible_directions_without_down) == 2:
                        return {left_location: left_accessible_directions_without_down}, f'{left_location} {left_accessible_directions_without_down} ATES'

                if squares.get(location, {}) == {'R', 'U'} and squares.get(right_location, {}) == {'L', 'U'}:
                    up_accessible_directions, _ = AdjacencyEliminationSolver.accessible_and_definite_directions(self.board.column_count,
                                                                                                                   self.board.row_count,
                                                                                                                   column_index, row_index - 1, squares)
                    up_accessible_directions_without_right = up_accessible_directions - {'R'}
                    if len(up_accessible_directions_without_right) == 2:
                        return {up_location: up_accessible_directions_without_right}, f'{up_location} {up_accessible_directions_without_right} ATES'

                if squares.get(location, {}) == {'R', 'D'} and squares.get(right_location, {}) == {'L', 'D'}:
                    down_accessible_directions, _ = AdjacencyEliminationSolver.accessible_and_definite_directions(self.board.column_count,
                                                                                                                   self.board.row_count,
                                                                                                                   column_index, row_index + 1, squares)
                    down_accessible_directions_without_right = down_accessible_directions - {'R'}
                    if len(down_accessible_directions_without_right) == 2:
                        return {down_location: down_accessible_directions_without_right}, f'{down_location} {down_accessible_directions_without_right} ATES'

        return {}, None

from solvers.adjacency_elimination_solver import AdjacencyEliminationSolver
from src.board import Board


class SmallCircleColumnEliminationSolver:
    def __init__(self, board: Board):
        self.board = board

    def solve(self, squares: dict[(int, int): set[str]]):
        for column_index in range(self.board.column_count):
            for row_index in range(self.board.row_count):
                location = (column_index, row_index)
                down_location = (column_index, row_index + 1)
                right_location = (column_index + 1, row_index)
                if squares.get(location, {}) == {'R', 'D'} and squares.get(down_location, {}) == {'R', 'U'}:
                    right_accessible_directions, _ = AdjacencyEliminationSolver.accessible_and_definite_directions(self.board.column_count,
                                                                                                             self.board.row_count,
                                                                                                             column_index + 1, row_index, squares)

                    right_accessible_directions_without_down = right_accessible_directions - {'D'}
                    if len(right_accessible_directions_without_down) == 2:
                        return {right_location: right_accessible_directions_without_down}, f'{right_location} {right_accessible_directions_without_down} SCCES'

        return {}, None

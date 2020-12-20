from unittest import TestCase

from src.board import Board
from src.solvers.full_row_solver import FullRowSolver


class RequiredSquareSolverTest(TestCase):
    def test_solve_adds_all_squares_from_row_when_row_number_equals_width(self):
        squares = FullRowSolver(Board([5, 3, 4, 2, 5, 4], [3, 4, 3, 2, 6, 5])).solve({})

        self.assertEqual(
            {
                (0, 4): {},
                (1, 4): {},
                (2, 4): {},
                (3, 4): {},
                (4, 4): {},
                (5, 4): {}
            },
            squares
        )

    def test_should_not_overwrite_filled_squares(self):
        squares = FullRowSolver(Board([5, 3, 4, 2, 5, 4], [3, 4, 3, 2, 6, 5])).solve({(1, 4): set('A')})

        self.assertEqual(
            {
                (0, 4): {},
                (1, 4): set('A'),
                (2, 4): {},
                (3, 4): {},
                (4, 4): {},
                (5, 4): {}
            },
            squares
        )

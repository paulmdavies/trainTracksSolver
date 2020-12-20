from unittest import TestCase

from src.board import Board
from src.solvers.full_row_solver import FullRowSolver


class RequiredSquareSolverTest(TestCase):
    def test_solve_adds_all_squares_from_row_when_row_number_equals_width(self):
        squares = FullRowSolver(Board([5, 3, 4, 2, 5, 4], [3, 4, 3, 2, 6, 5])).solve({})

        self.assertEqual(
            {
                (0, 4): 'Q',
                (1, 4): 'Q',
                (2, 4): 'Q',
                (3, 4): 'Q',
                (4, 4): 'Q',
                (5, 4): 'Q'
            },
            squares
        )

    def test_should_not_overwrite_filled_squares(self):
        squares = FullRowSolver(Board([5, 3, 4, 2, 5, 4], [3, 4, 3, 2, 6, 5])).solve({(1, 4): 'the-existing-value'})

        self.assertEqual(
            {
                (0, 4): 'Q',
                (1, 4): 'the-existing-value',
                (2, 4): 'Q',
                (3, 4): 'Q',
                (4, 4): 'Q',
                (5, 4): 'Q'
            },
            squares
        )

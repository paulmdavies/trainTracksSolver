from src.board import Board
from src.board_printer import BoardPrinter
from src.solvers.adjacency_elimination_solver import AdjacencyEliminationSolver
from src.solvers.adjacency_required_solver import AdjacencyRequiredSolver
from src.solvers.complete_column_requirement_solver import CompleteColumnRequirementSolver
from src.solvers.complete_column_solver import CompleteColumnSolver
from src.solvers.complete_row_requirement_solver import CompleteRowRequirementSolver
from src.solvers.complete_row_solver import CompleteRowSolver
from src.solvers.dead_end_elimination_solver import DeadEndEliminationSolver
from src.solvers.ends_one_side_column_solver import EndsOneSideColumnSolver
from src.solvers.full_row_solver import FullRowSolver
from src.solvers.one_requirement_remaining_column_solver import OneRequirementRemainingColumnSolver
from src.solvers.one_requirement_remaining_row_solver import OneRequirementRemainingRowSolver
from src.solvers.small_circle_column_elimination_solver import SmallCircleColumnEliminationSolver


class BoardSolver:
    @staticmethod
    def solve(board: Board, squares: dict[(int, int), str]):
        solvers = [
            FullRowSolver(board),
            AdjacencyRequiredSolver(board),
            AdjacencyEliminationSolver(board),
            CompleteRowSolver(board),
            CompleteColumnSolver(board),
            DeadEndEliminationSolver(board),
            CompleteColumnRequirementSolver(board),
            CompleteRowRequirementSolver(board),
            OneRequirementRemainingColumnSolver(board),
            OneRequirementRemainingRowSolver(board),
            EndsOneSideColumnSolver(board),
            SmallCircleColumnEliminationSolver(board)
        ]

        while True:
            loop_start_squares = squares
            for solver in solvers:
                (new_squares, description) = solver.solve(squares)
                squares = squares | new_squares
                if loop_start_squares != squares:
                    print(description)
                    break
            if loop_start_squares == squares:
                break

        finished = len(squares.items()) == board.row_count * board.column_count and \
                   {} not in squares.values()
        if finished:
            print('Finished')
        else:
            print('Done as much as I can')
        print(
            BoardPrinter(
                board
            ).print(
                squares,
                not finished
            )
        )


if __name__ == '__main__':
    name, board, squares = Board.load_compact('2,534254,345265,03LU25LD44LD')
    BoardSolver.solve(board, squares)

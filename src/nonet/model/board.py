import logging
from nonet.model.cell import Cell, DIGITS
from typing import Self

logger = logging.getLogger(__name__)
SIZE = 9


def _check_index(i: int, name: str) -> None:
    """
    Check whether an index is within range 0-8. Raises IndexError if not.

    :param i: Index to be checked.
    :param name: Name of parameter being checked.
    :raises IndexError: Index out of range.
    """
    if not 0 <= i < SIZE:
        raise IndexError(f"{name} must be between 0-8, received {i}")


class Board:
    """
    A sudoku board representation.

    :ivar grid: The grid of cells on a sudoku board.
    :vartype grid: list[list[Cell]]
    """

    def __init__(self):
        self.grid = [[Cell() for _ in range(SIZE)] for _ in range(SIZE)]

    def __str__(self):
        board_string = ""
        for i in range(SIZE):
            if i != 0:
                if i % 3 == 0:
                    board_string += "\n-----+-----+-----\n"
                else:
                    board_string += "\n"
            for j in range(SIZE):
                if j != 0:
                    if j % 3 == 0:
                        board_string += "|"
                    else:
                        board_string += " "
                value = self.get(i, j).value
                board_string += "*" if value == 0 else str(value)
        return board_string

    @staticmethod
    def check_pos(row: int, col: int) -> None:
        """
        Check whether a position is valid on the board. Raises IndexError if not.

        :param row: Row to be checked.
        :param col: Column to be checked.
        :raises IndexError: Index out of range.
        """
        _check_index(row, "row")
        _check_index(col, "col")

    @classmethod
    def from_string(cls, puzzle_string: str) -> Self:
        """
        Generate a Board object from a puzzle string. 0 means an empty cell. Any
        other digit becomes a given.

        :param puzzle_string: 81-length puzzle string to be parsed.
        :return: A Board object with Cells filled based on the puzzle string.
        :raises ValueError: If the string is not 81 characters long or when
                            non-numeric characters exist.
        """
        board = cls()
        puzzle_len = len(puzzle_string)
        if puzzle_len != SIZE * SIZE:
            raise ValueError(
                f"from_string takes exactly 81 characters, received {puzzle_len}",
            )
        if not set(puzzle_string) <= set("0123456789"):
            raise ValueError(
                f"from_string takes only digits, received "
                f"{set(puzzle_string) - set("0123456789")}",
            )
        for i in range(SIZE):
            for j in range(SIZE):
                value = int(puzzle_string[i * SIZE + j])
                board.grid[i][j] = Cell(value, value != 0)
        return board

    def get(self, row: int, col: int) -> Cell:
        """
        Get a Cell from the Board.

        :param row: Zero-indexed row of the Cell to be returned.
        :param col: Zero-indexed column of the Cell to be returned.
        :return: Cell in position (row, col).
        :raises IndexError: Index out of range.
        """
        Board.check_pos(row, col)
        return self.grid[row][col]

    def set(self, row: int, col: int, value: int) -> None:
        """
        Place a value and clear candidates in the Cell at (row, col).

        :param row: Zero-indexed row of the Cell to be set.
        :param col: Zero-indexed column of the Cell to be set.
        :param value: Value to be set.
        :raises ValueError: If the Cell is given or if value is not in DIGITS.
        :raises IndexError: Index out of range.
        """
        Board.check_pos(row, col)
        if self.grid[row][col].is_given:
            raise ValueError("Cannot set a given cell")
        if value not in DIGITS:
            raise ValueError(f"Cell value can only be set to 1-9, received {value}")
        logger.debug("Setting Cell at (%d, %d) to %d", row, col, value)
        self.grid[row][col].value = value
        self.grid[row][col].candidates.clear()

    def clear(self, row: int, col: int) -> None:
        """
        Clear Cell value at the given position. Reset candidate list.

        :param row: Zero-indexed row of the Cell to be cleared.
        :param col: Zero-indexed column of the Cell to be cleared.
        :raises ValueError: If the Cell is given.
        :raises IndexError: Index out of range.
        """
        Board.check_pos(row, col)
        if self.grid[row][col].is_given:
            raise ValueError("Cannot clear a given cell")
        logger.debug("Clearing Cell at (%d, %d)", row, col)
        self.grid[row][col].value = 0
        self.grid[row][col].candidates = set(DIGITS)

    def row(self, row: int) -> list[Cell]:
        """
        Get a row from the Board.

        :param row: Zero-indexed row to be returned.
        :return: List of cells in row.
        :raises IndexError: Index out of range.
        """
        _check_index(row, "row")
        return list(self.grid[row])

    def col(self, col: int) -> list[Cell]:
        """
        Get a column from the Board.

        :param col: Zero-indexed column to be returned.
        :return: List of cells in col.
        :raises IndexError: Index out of range.
        """
        _check_index(col, "col")
        return [self.grid[i][col] for i in range(SIZE)]

    def box(self, box: int) -> list[Cell]:
        """
        Get a box from the Board.

        :param box: Zero-indexed box to be returned. From left to right, then top to
                    bottom.
        :return: List of cells in box in row-major order (row by row).
        :raises IndexError: Index out of range.
        """
        _check_index(box, "box")
        row_0 = (box // 3) * 3
        col_0 = (box % 3) * 3
        return [self.grid[i][j] for i in range(row_0, row_0 + 3) for j in
            range(col_0, col_0 + 3)]

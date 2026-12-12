from sudoku_solver.model.cell import Cell, DIGITS
from typing import Self


def _check_index(i: int, name: str) -> None:
    if not 0 <= i < 9:
        raise IndexError(f"{name} must be between 0-8, received {i}")


def _check_pos(row: int, col: int) -> None:
    _check_index(row, "row")
    _check_index(col, "col")


class Board:
    def __init__(self):
        self.grid = [[Cell() for _ in range(9)] for _ in range(9)]

    def __str__(self):
        board_string = ""
        for i in range(9):
            if i != 0:
                if i % 3 == 0:
                    board_string += "\n-----+-----+-----\n"
                else:
                    board_string += "\n"
            for j in range(9):
                if j != 0:
                    if j % 3 == 0:
                        board_string += "|"
                    else:
                        board_string += " "
                value = self.get(i, j).value
                board_string += "*" if value == 0 else str(value)
        return board_string

    def _check_index(self, i: int, name: str) -> None:
        if not 0 <= i < 9:
            raise IndexError(f"{name} must be between 0-8, received {i}")

    def _check_pos(self, row: int, col: int) -> None:
        self._check_index(row, "row")
        self._check_index(col, "col")

    @classmethod
    def from_string(cls, puzzle_string: str) -> Self:
        board = cls()
        puzzle_len = len(puzzle_string)
        if puzzle_len != 81:
            raise ValueError(
                f"from_string takes exactly 81 characters, received {puzzle_len}",
            )
        if not set(puzzle_string) <= set("0123456789"):
            raise ValueError(
                f"from_string takes only digits, received "
                f"{set(puzzle_string) - set("0123456789")}",
            )
        for i in range(9):
            for j in range(9):
                value = int(puzzle_string[i * 9 + j])
                board.grid[i][j] = Cell(value, value != 0)
        return board

    def get(self, row: int, col: int) -> Cell:
        self._check_pos(row, col)
        return self.grid[row][col]

    def set(self, row: int, col: int, value: int) -> None:
        self._check_pos(row, col)
        if self.grid[row][col].is_given:
            raise ValueError("Cannot set a given cell")
        if value not in DIGITS:
            raise ValueError(f"Cell value can only be set to 1-9, received {value}")
        self.grid[row][col].value = value
        self.grid[row][col].candidates.clear()

    def clear(self, row: int, col: int) -> None:
        self._check_pos(row, col)
        if self.grid[row][col].is_given:
            raise ValueError("Cannot clear a given cell")
        self.grid[row][col].value = 0
        self.grid[row][col].candidates = set(DIGITS)

    def row(self, row: int) -> list[Cell]:
        self._check_index(row, "row")
        return list(self.grid[row])

    def col(self, col: int) -> list[Cell]:
        self._check_index(col, "col")
        return [self.grid[i][col] for i in range(9)]

    def box(self, box: int) -> list[Cell]:
        self._check_index(box, "box")
        row_0 = (box // 3) * 3
        col_0 = (box % 3) * 3
        return [self.grid[i][j] for i in range(row_0, row_0 + 3) for j in
            range(col_0, col_0 + 3)]

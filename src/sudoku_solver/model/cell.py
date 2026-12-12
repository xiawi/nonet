from dataclasses import dataclass, field

DIGITS = frozenset(range(1, 10))
"""Valid Cell values (1-9)."""


@dataclass
class Cell:
    """
    A cell in a sudoku board.

    :ivar value: The value of the cell. 0 means empty.
    :vartype value: int
    :ivar candidates: Values that are still possible for the cell. An empty set on an
                        empty cell means a contradiction.
    :vartype candidates: set[int]
    :ivar is_given: Whether the cell is given (non-editable).
    :vartype is_given: bool
    """
    value: int = 0
    candidates: set[int] = field(default_factory=lambda: set(DIGITS), init=False)
    is_given: bool = False

    def __post_init__(self):
        if self.value not in DIGITS | {0}:
            raise ValueError(f"Value must be in the range 0-9, got {self.value}")
        if self.value == 0 and self.is_given:
            raise ValueError("Given value cannot be zero")
        if self.value > 0:
            self.candidates.clear()

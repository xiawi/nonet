from dataclasses import dataclass, field


DIGITS = frozenset(range(1, 10))

@dataclass
class Cell:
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

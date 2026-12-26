import logging
from nonet.model.board import Board, SIZE
from nonet.viewmodel.cell_view_model import CellViewModel

logger = logging.getLogger(__name__)


class BoardViewModel:
    def __init__(self, board: Board):
        self._board = board
        self.display = [[CellViewModel() for _ in range(SIZE)] for _ in
            range(SIZE)]
        self.selected: tuple[int, int] | None = None
        self.refresh()

    def select(self, row, col) -> None:
        """
        Select the cell at the given row, col.
        :param row: Row of cell to be selected.
        :param col: Column of cell to be selected.
        """
        logger.debug("Selecting cell at (%d, %d)", row, col)
        Board.check_pos(row, col)
        self.selected = (row, col)
        self.refresh()

    def enter(self, digit: int) -> None:
        """
        Enter digit into selected cell. If selected cell is given, do nothing.
        :param digit: Digit to be entered into selected cell.
        """
        if self.selected is not None:
            row, col = self.selected
            cell = self._board.get(row, col)
            if not cell.is_given:
                logger.debug("Entering digit at (%d, %d) to %d", row, col, digit)
                self._board.set(row, col, digit)
                self.refresh()

    def erase(self) -> None:
        """
        Erase digit from selected cell if applicable. If selected cell is given,
        do nothing.
        """
        if self.selected is not None:
            row, col = self.selected
            cell = self._board.get(row, col)
            if not cell.is_given:
                logger.debug("Erasing digit at (%d, %d)", row, col)
                self._board.clear(row, col)
                self.refresh()

    def refresh(self) -> None:
        for row in range(SIZE):
            for col in range(SIZE):
                cell = self._board.get(row, col)
                value = str(cell.value) if cell.value != 0 else ""
                cell_vm = self.display[row][col]
                cell_vm.text = value
                cell_vm.is_given = cell.is_given
                cell_vm.is_selected = (row, col) == self.selected

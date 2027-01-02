from nicegui import ui

from nonet.viewmodel.board_view_model import BoardViewModel
from nonet.model.board import SIZE


def _box_classes(row: int, col: int) -> str:
    classes = []
    if row % 3 == 0:
        classes.append("box-top")
    if col % 3 == 0:
        classes.append("box-left")
    if row == SIZE - 1:
        classes.append("box-bottom")
    if col == SIZE - 1:
        classes.append("box-right")
    return ' '.join(classes)


class BoardView:
    def __init__(self, vm: BoardViewModel):
        self._vm = vm
        self._build()

    def _build(self) -> None:
        with ui.grid(columns=SIZE, rows=SIZE).classes("board"):
            for row in range(SIZE):
                for col in range(SIZE):
                    cell_vm = self._vm.display[row][col]
                    with ui.element("div").classes("cell").classes(
                            _box_classes(row, col),
                    ) as cell_div:
                        ui.element("div").classes(
                            "cell-highlight",
                        ).bind_visibility_from(cell_vm, "is_selected")
                        ui.label().classes("cell-text").bind_text_from(cell_vm, "text")
                    cell_div.on("click", lambda r=row, c=col: self._vm.select(r, c))

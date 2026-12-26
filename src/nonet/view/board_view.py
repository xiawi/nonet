from nicegui import ui

from nonet.viewmodel.board_view_model import BoardViewModel
from nonet.model.board import SIZE


class BoardView:
    def __init__(self, vm: BoardViewModel):
        self._vm = vm
        self._build()

    def _build(self) -> None:
        with ui.grid(columns=SIZE, rows=SIZE).classes("board"):
            for row in range(SIZE):
                for col in range(SIZE):
                    cell_vm = self._vm.display[row][col]
                    with ui.element("div").classes("cell") as cell_div:
                        ui.label().bind_text_from(cell_vm, "text")
                    cell_div.on("click", lambda r=row, c=col: self._vm.select(r, c))

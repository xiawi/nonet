import logging
from nicegui import ui
from nonet.logging_config import configure_logging
from nonet.model.board import Board
from nonet.view.board_view import BoardView
from nonet.view.theme import apply_theme, DEFAULT_THEME
from nonet.viewmodel.board_view_model import BoardViewModel


def root() -> None:
    board = Board.from_string(
        "530070000600195000098000060800060003400803001700020006060000280000419005000080079",
    )
    vm = BoardViewModel(board)
    apply_theme(DEFAULT_THEME)
    BoardView(vm)


def main() -> None:
    configure_logging(logging.INFO)
    ui.run(root, reload=False, native=True)

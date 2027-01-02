import logging
from nicegui import ui
from nonet.logging_config import configure_logging
from nonet.view.app import root

if __name__ in {"__main__", "__mp_main__"}:
    configure_logging(logging.DEBUG)
    ui.run(root, native=True)

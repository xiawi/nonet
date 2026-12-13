from nicegui import ui

def root() -> None:
    ui.label("Hello World!")

def main() -> None:
    ui.run(root, reload=False)
from nicegui import ui

DEFAULT_THEME = {
    "cell-size": "40px",
    "cell-border": "#999999",
    "box-border": "#333333",
    "cell-selected-bg": "#bfdbfe",
}

BASE_CSS = """
.board { gap: 0; }
    
.cell {
    width: var(--cell-size); 
    height: var(--cell-size); 
    border: 1px solid var(--cell-border);
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.cell-highlight {
    position: absolute;
    inset: 0;
    background: var(--cell-selected-bg);
}

.cell-text {
    position: relative;
}

.box-top    { border-top:    2px solid var(--box-border); }
.box-left   { border-left:   2px solid var(--box-border); }
.box-bottom { border-bottom: 2px solid var(--box-border); }
.box-right  { border-right:  2px solid var(--box-border); }
"""

def root_block(theme: dict[str, str]) -> str:
    root = ":root {"
    for name, value in theme.items():
        root += " --"
        root += name
        root += ": "
        root += value
        root += "; "
    root += "}"
    return root

def apply_theme(theme: dict[str, str]) -> None:
    ui.add_css(root_block(theme) + BASE_CSS)
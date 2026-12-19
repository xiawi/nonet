from nicegui import binding

@binding.bindable_dataclass
class CellViewModel:
    text: str = ""
    is_given: bool = False
    is_selected: bool = False
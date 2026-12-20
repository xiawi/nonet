import pytest

from nonet.model.board import Board, SIZE
from nonet.model.cell import DIGITS
from nonet.viewmodel.board_view_model import BoardViewModel

PUZZLE = (
    "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
)


@pytest.fixture
def board():
    return Board.from_string(PUZZLE)


@pytest.fixture
def vm(board):
    return BoardViewModel(board)


def assert_unchanged(board: Board, puzzle_string: str):
    rebuilt = "".join(
        str(board.get(i, j).value) for i in range(SIZE) for j in range(SIZE)
    )
    assert rebuilt == puzzle_string


def assert_in_sync(board: Board, vm: BoardViewModel):
    for row in range(SIZE):
        for col in range(SIZE):
            cell = board.get(row, col)
            cell_vm = vm.display[row][col]
            if cell.value > 0:
                assert cell_vm.text == str(cell.value)
            else:
                assert cell_vm.text == ""
            assert cell_vm.is_given == cell.is_given
            assert cell_vm.is_selected == (vm.selected == (row, col))


def test_board_vm_display_matches_board_model(board, vm):
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col",
    [
        (i, j) for i in range(9) for j in range(9)
    ],
)
def test_selecting_cell_correctly_updates_display(board, vm, row, col):
    vm.select(row, col)
    assert vm.display[row][col].is_selected
    assert_unchanged(board, PUZZLE)
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col",
    [
        (0, 0),
        (8, 8),
    ],
)
def test_selecting_given_is_allowed(board, vm, row, col):
    vm.select(row, col)
    assert vm.display[row][col].is_given
    assert vm.display[row][col].is_selected
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col, row1, col1",
    [
        (0, 0, 1, 1),
        (8, 8, 7, 7),
    ],
)
def test_selecting_new_cell_deselects_old_cell(board, vm, row, col, row1, col1):
    vm.select(row, col)
    vm.select(row1, col1)
    assert not vm.display[row][col].is_selected
    assert vm.display[row1][col1].is_selected
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col",
    [
        (0, 9),
        (9, 0),
        (-1, 0),
        (0, -1),
    ],
)
def test_selecting_bad_index_raises_index_error(vm, row, col):
    with pytest.raises(IndexError):
        vm.select(row, col)


@pytest.mark.parametrize(
    "row1, col1, row2, col2",
    [
        (0, 0, -1, -1),
        (8, 8, 9, 9),
    ],
)
def test_selecting_bad_index_keeps_previous_selection(
    board,
    vm,
    row1,
    col1,
    row2,
    col2,
):
    vm.select(row1, col1)
    with pytest.raises(IndexError):
        vm.select(row2, col2)
    assert vm.selected == (row1, col1)


@pytest.mark.parametrize(
    "row, col, digit",
    [
        (0, 2, 3),
        (8, 6, 7),
    ],
)
def test_entering_digit_on_empty_cell_updates_board(board, vm, row, col, digit):
    vm.select(row, col)
    vm.enter(digit)
    assert board.get(row, col).value == digit
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col, digit1, digit2",
    [
        (0, 2, 3, 4),
        (8, 6, 7, 5),
    ],
)
def test_entering_digit_on_previously_entered_cell_overwrites_it(
    board,
    vm,
    row,
    col,
    digit1,
    digit2,
):
    vm.select(row, col)
    vm.enter(digit1)
    vm.enter(digit2)
    assert board.get(row, col).value == digit2
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col, digit",
    [
        (0, 0, 1),
        (8, 8, 1),
    ],
)
def test_entering_digit_on_given_cell_yields_no_changes(board, vm, row, col, digit):
    vm.select(row, col)
    vm.enter(digit)
    assert_unchanged(board, PUZZLE)
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "digit",
    [
        1, 4, 9,
    ],
)
def test_entering_digit_when_nothing_selected_yields_no_changes(board, vm, digit):
    vm.enter(digit)
    assert_unchanged(board, PUZZLE)
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col",
    [
        (0, 2),
        (8, 6),
    ],
)
def test_entering_zero_raises_value_error(vm, row, col):
    vm.select(row, col)
    with pytest.raises(ValueError):
        vm.enter(0)


@pytest.mark.parametrize(
    "row, col, digit",
    [
        (0, 2, 3),
        (8, 6, 7),
    ],
)
def test_erasing_previously_entered_cell_correctly_updates_board(
    board,
    vm,
    row,
    col,
    digit,
):
    vm.select(row, col)
    vm.enter(digit)
    vm.erase()
    assert board.get(row, col).value == 0
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col",
    [
        (0, 2),
        (8, 6),
    ],
)
def test_erasing_empty_non_given_cell_yields_no_changes(board, vm, row, col):
    vm.select(row, col)
    vm.erase()
    assert_unchanged(board, PUZZLE)
    assert_in_sync(board, vm)


@pytest.mark.parametrize(
    "row, col",
    [
        (0, 0),
        (8, 8),
    ],
)
def test_erasing_given_cell_yields_no_changes(board, vm, row, col):
    vm.select(row, col)
    vm.erase()
    assert_unchanged(board, PUZZLE)
    assert_in_sync(board, vm)


def test_erasing_when_nothing_selected_yields_no_changes(board, vm):
    vm.erase()
    assert_unchanged(board, PUZZLE)
    assert_in_sync(board, vm)

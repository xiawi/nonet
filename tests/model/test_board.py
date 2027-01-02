import pytest

from nonet.model.board import Board, SIZE
from nonet.model.cell import DIGITS

PUZZLE = (
    "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
)

BOX_PUZZLE = (
    "123123123456456456789789789123123123456456456789789789123123123456456456789789789"
)


@pytest.fixture
def board():
    return Board.from_string(PUZZLE)


def test_default_board_is_empty():
    board = Board()
    for row in range(SIZE):
        for col in range(SIZE):
            cell = board.get(row, col)
            assert cell.value == 0
            assert cell.candidates == set(DIGITS)
            assert not cell.is_given


@pytest.mark.parametrize(
    "bad",
    [
        "1",
        "987654567890",
        "19870235678901236890123689012368901236890123568901235678123451230000004000"
        ".000005",
        "-012351234123412341234124",
    ],
)
def test_bad_from_string_raises_value_error(bad):
    with pytest.raises(ValueError):
        Board.from_string(bad)


def test_from_string_round_trip(board):
    rebuilt = "".join(
        str(board.get(i, j).value) for i in range(SIZE) for j in range(SIZE)
    )
    assert rebuilt == PUZZLE


@pytest.mark.parametrize(
    "row, col",
    [
        (i, j) for i in range(SIZE) for j in range(SIZE)
    ],
)
def test_get_returns_correct_value(board, row, col):
    cell = board.get(row, col)
    assert cell.value == int(PUZZLE[col + row * SIZE])


@pytest.mark.parametrize(
    "row, col",
    [
        (-1, 9),
        (9, -1),
        (-1, 8),
        (0, 9),
    ],
)
def test_bad_index_get_raises_index_error(board, row, col):
    with pytest.raises(IndexError):
        board.get(row, col)


@pytest.mark.parametrize(
    "row, col, value",
    [
        (i, j, k) for i in (0, 8) for j in (0, 8) for k in (1, 9)
    ],
)
def test_set_saves_correct_value_and_clears_candidates(row, col, value):
    board = Board()
    board.set(row, col, value)
    cell = board.get(row, col)
    assert cell.value == value
    assert len(cell.candidates) == 0
    assert not cell.is_given


@pytest.mark.parametrize(
    "row, col, value",
    [
        (i, j, k) for i in (0, 8) for j in (0, 8) for k in (1, 9)
    ],
)
def test_set_does_not_affect_other_cells(row, col, value):
    board = Board()
    board.set(row, col, value)
    for i in range(SIZE):
        for j in range(SIZE):
            if i != row or j != col:
                cell = board.get(i, j)
                assert cell.value == 0
                assert cell.candidates == set(DIGITS)
                assert not cell.is_given


@pytest.mark.parametrize(
    "row, col, value",
    [
        (0, 0, 2),
        (8, 8, 8),
    ],
)
def test_set_on_given_cell_raises_value_error(board, row, col, value):
    with pytest.raises(ValueError):
        board.set(row, col, value)


@pytest.mark.parametrize(
    "row, col, value",
    [
        (i, j, k) for i in (0, 8) for j in (0, 8) for k in (1, 9)
    ],
)
def test_set_on_previously_set_cell_saves_correctly_and_clears_candidates(
    row,
    col,
    value,
):
    board = Board()
    board.set(row, col, 5)
    board.set(row, col, value)
    cell = board.get(row, col)
    assert cell.value == value
    assert len(cell.candidates) == 0
    assert not cell.is_given


@pytest.mark.parametrize(
    "row, col, value",
    [
        (-1, 9, 1),
        (9, -1, 2),
        (-1, 8, 3),
        (0, 9, 4),
    ],
)
def test_bad_index_set_raises_index_error(board, row, col, value):
    with pytest.raises(IndexError):
        board.set(row, col, value)


@pytest.mark.parametrize(
    "row, col, value",
    [
        (i, j, k) for i in (0, 8) for j in (0, 8) for k in (0, 10)
    ],
)
def test_bad_value_set_raises_value_error(board, row, col, value):
    with pytest.raises(ValueError):
        board.set(row, col, value)


@pytest.mark.parametrize(
    "row, col",
    [
        (i, j) for i in (0, 8) for j in (0, 8)
    ],
)
def test_clear_saves_correct_value(row, col):
    board = Board()
    board.set(row, col, 5)
    board.clear(row, col)
    cell = board.get(row, col)
    assert cell.value == 0
    assert cell.candidates == set(DIGITS)
    assert not cell.is_given


@pytest.mark.parametrize(
    "row, col",
    [
        (-1, 9),
        (9, -1),
        (-1, 8),
        (0, 9),
    ],
)
def test_bad_index_clear_raises_index_error(row, col):
    board = Board()
    with pytest.raises(IndexError):
        board.clear(row, col)


@pytest.mark.parametrize(
    "row, col",
    [
        (0, 0),
        (8, 8),
    ],
)
def test_clear_given_cell_raises_value_error(board, row, col):
    with pytest.raises(ValueError):
        board.clear(row, col)


@pytest.mark.parametrize("row", [i for i in range(SIZE)])
def test_row_gets_correct_list(board, row):
    cells = board.row(row)
    for i in range(len(cells)):
        assert cells[i].value == int(PUZZLE[i + row * SIZE])


@pytest.mark.parametrize("row", [-1, 9])
def test_bad_row_raises_index_error(board, row):
    with pytest.raises(IndexError):
        board.row(row)


@pytest.mark.parametrize(
    "row",
    [i for i in range(SIZE)],
)
def test_row_returns_different_list_from_board(board, row):
    assert board.row(row) is not board.grid[row]


@pytest.mark.parametrize(
    "col",
    [i for i in range(SIZE)],
)
def test_col_gets_correct_list(board, col):
    cells = board.col(col)
    for i in range(len(cells)):
        assert cells[i].value == int(PUZZLE[col + i * SIZE])


@pytest.mark.parametrize("col", [-1, 9])
def test_bad_col_raises_index_error(board, col):
    with pytest.raises(IndexError):
        board.col(col)


@pytest.mark.parametrize(
    "box",
    [i for i in range(SIZE)],
)
def test_box_returns_correct_list(box):
    board = Board.from_string(BOX_PUZZLE)
    cells = board.box(box)
    for i in range(len(cells)):
        assert cells[i].value == i + 1


@pytest.mark.parametrize("box", [-1, 9])
def test_bad_box_raises_index_error(board, box):
    with pytest.raises(IndexError):
        board.box(box)

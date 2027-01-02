import pytest

from nonet.model.cell import Cell, DIGITS


def test_default_cell_is_empty_with_all_candidates():
    cell = Cell()
    assert cell.value == 0
    assert cell.candidates == set(DIGITS)
    assert not cell.is_given


def test_zero_given_value_raises_value_error():
    with pytest.raises(ValueError):
        Cell(0, True)


@pytest.mark.parametrize("bad", [-1, 10, 42])
def test_invalid_values_raise_value_error(bad):
    with pytest.raises(ValueError):
        Cell(bad)


@pytest.mark.parametrize("valid", sorted(DIGITS))
def test_filled_cell_keeps_values_and_has_no_candidates(valid):
    cell = Cell(valid)
    assert cell.value == valid
    assert len(cell.candidates) == 0


def test_two_cells_have_different_candidates():
    a, b = Cell(), Cell()
    assert a.candidates is not b.candidates

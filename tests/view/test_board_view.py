import pytest

# noinspection PyProtectedMember
from nonet.view.board_view import _box_classes

@pytest.mark.parametrize(
    "row, col, expected",
    [
        (0, 0, {"box-top", "box-left"}),
        (8, 8, {"box-bottom", "box-right"}),
        (0, 8, {"box-top", "box-right"}),
        (8, 0, {"box-bottom", "box-left"}),
        (4, 4, set()),
        (1, 3, {"box-left"}),
        (3, 1, {"box-top"}),
        (7, 8, {"box-right"}),
        (8, 4, {"box-bottom"})
    ]
)
def test_box_classes(row, col, expected):
    assert set(_box_classes(row, col).split()) == expected
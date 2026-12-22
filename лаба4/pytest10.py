import pytest
from functions import divide_elements


def test_int_values():
    assert divide_elements([12, -18, 6], 6) == [2.0, -3.0, 1.0]


def test_float_values():
    assert divide_elements([4.5, 2.25], 2.25) == [2.0, 1.0]


def test_div_by_zero():
    with pytest.raises(ValueError):
        divide_elements([5, 10, 15], 0)
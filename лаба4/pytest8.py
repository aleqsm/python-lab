from functions import flatten_list


def test_already_flat():
    assert flatten_list([7, 8, 9]) == [7, 8, 9]


def test_deep_lists():
    assert flatten_list([10, [20, [30, 40], 50], [60]]) == [10, 20, 30, 40, 50, 60]


def test_nested_empty():
    assert flatten_list([[], [5, []], [[[]]]]) == [5]


def test_empty_input():
    assert flatten_list([]) == []
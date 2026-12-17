from functions import group_by_length


def test_mixed_words():
    assert group_by_length(["minsk", "bus", "tram", "car", "metro"]) == {
        5: ["minsk", "metro"],
        3: ["bus", "car"],
        4: ["tram"],
    }


def test_uniform_words():
    assert group_by_length(["bike", "road", "park"]) == {4: ["bike", "road", "park"]}


def test_no_words():
    assert group_by_length([]) == {}


def test_with_blanks():
    assert group_by_length(["", "go", "", "ok"]) == {0: ["", ""], 2: ["go", "ok"]}
from functions import is_pangram


def test_alphabet():
    assert is_pangram("abcdefghijklmnopqrstuvwxyz") is True


def test_qwerty():
    assert is_pangram("qwertyuiopasdfghjklzxcvbnm") is True


def test_not_pangram():
    assert is_pangram("abcdefghijklmnopqrstuvwxy") is False


def test_empty():
    assert is_pangram("") is False


def test_with_symbols():
    assert is_pangram("qwertyuiopasdfghjklzxcvbnm! 123, .") is True
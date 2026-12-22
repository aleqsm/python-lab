from functions import is_strong_password


def test_good_pwd():
    assert is_strong_password("Minsk#2026x") is True


def test_too_few_chars():
    assert is_strong_password("Qw1!") is False


def test_missing_digit():
    assert is_strong_password("Winter@Minsk") is False


def test_missing_upper():
    assert is_strong_password("winter@2026") is False


def test_missing_lower():
    assert is_strong_password("WINTER@2026") is False


def test_missing_symbol():
    assert is_strong_password("Winter2026") is False
import pytest
from functions import word_frequency


@pytest.fixture
def sample_lines():
    return {
        "register": "Tea, tea! Coffee and TEA.",
        "nothing": "",
        "marks": '"Morning," rain... morning?',
    }


def test_register(sample_lines):
    assert word_frequency(sample_lines["register"]) == {"tea": 3, "coffee": 1, "and": 1}


def test_marks(sample_lines):
    assert word_frequency(sample_lines["marks"]) == {"morning": 2, "rain": 1}


def test_nothing(sample_lines):
    assert word_frequency(sample_lines["nothing"]) == {}
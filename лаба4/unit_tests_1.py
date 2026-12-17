import unittest
from functions import count_vowels


class TestTask1(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg rhythm"), 1)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("PyThOn ПриВеТ"), 4)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("Hello, 123! Мир?"), 4)


if __name__ == "__main__":
    unittest.main()
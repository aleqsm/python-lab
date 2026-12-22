import unittest
from functions import compress_string


class TestCompress(unittest.TestCase):
    def test_packed(self):
        self.assertEqual(compress_string("zzzzmmqqqqqrr"), "z4m2q5r2")

    def test_unique_chars(self):
        self.assertEqual(compress_string("kltp"), "kltp")

    def test_one_letter(self):
        self.assertEqual(compress_string("b"), "b")

    def test_empty_line(self):
        self.assertEqual(compress_string(""), "")


if __name__ == "__main__":
    unittest.main()
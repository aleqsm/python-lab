import unittest
from functions import find_common_elements


class TestTask2(unittest.TestCase):
    def test_common(self):
        self.assertEqual(find_common_elements([1, 2, 3], [2, 3, 4]), [2, 3])

    def test_different(self):
        self.assertEqual(find_common_elements([1, 2], [3, 4]), [])

    def test_empty(self):
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements([1, 2], []), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_duplicates_order(self):
        self.assertEqual(find_common_elements([4, 2, 4, 1, 2], [2, 4, 4]), [4, 2])


if __name__ == "__main__":
    unittest.main()
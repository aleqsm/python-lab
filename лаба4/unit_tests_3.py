import unittest
from functions import is_prime


class TestTask3(unittest.TestCase):
    def test_edge_cases(self):
        self.assertFalse(is_prime(-10))
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_composite(self):
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(9))
        self.assertFalse(is_prime(100))

    def test_primes(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(17))
        self.assertTrue(is_prime(104729))


if __name__ == "__main__":
    unittest.main()